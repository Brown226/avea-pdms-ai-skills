#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AVEVA PDMS CHM 文档解析脚本

功能:
1. 扫描 chm_extract_* 目录下的所有 HTML 文件
2. 提取类名、方法签名、属性、描述等信息
3. 生成结构化的 JSON 索引文件
4. 更新 aveva-apidoc-index 的 class-lookup.json

用法:
    python scripts/parse_chm_docs.py

输出:
    - .lingma/skills/aveva-apidoc-index/assets/class-lookup.json
    - .lingma/skills/aveva-apidoc-index/assets/module-index-updated.json
    - docs/api-catalog.md (可选,人类可读的 API 目录)
"""

import os
import re
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from html.parser import HTMLParser


class HtmlContentExtractor(HTMLParser):
    """HTML 内容解析器,提取标题和描述文本"""

    def __init__(self):
        super().__init__()
        self.title = ""
        self.description = ""
        self.in_title = False
        self.in_description = False
        self.description_depth = 0
        self.current_tag = ""
        self.text_buffer = ""

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.in_title = True
        elif tag == "p":
            if not self.description:
                self.in_description = True
                self.description_depth = 1

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "p" and self.in_description:
            self.in_description = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data.strip()
        elif self.in_description:
            self.description += data.strip()


def extract_html_info(file_path: str) -> Tuple[str, str]:
    """从 HTML 文件中提取标题和描述"""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read(5000)  # 只读取前5000字符

        parser = HtmlContentExtractor()
        parser.feed(content)

        title = parser.title.strip()
        desc = parser.description.strip()

        # 清理描述(取第一句)
        if desc:
            desc = desc.split("\n")[0][:200]  # 限制长度

        return title, desc
    except Exception as e:
        return "", f"Error: {str(e)}"


def parse_filename(filename: str) -> Optional[Dict[str, str]]:
    """
    解析文件名,提取命名空间、类名、成员类型等信息

    示例:
        Aveva.Pdms.Database.DbElement.html
        -> {namespace: 'Aveva.Pdms.Database', class: 'DbElement', member: None}

        Aveva.ApplicationFramework.Presentation.ButtonTool.Caption.html
        -> {namespace: 'Aveva.ApplicationFramework.Presentation', class: 'ButtonTool', member: 'Caption'}
    """
    if not filename.endswith(".html"):
        return None

    # 跳过特殊文件
    skip_patterns = [
        "Hierarchy.html",
        "Members.html",
        "Properties.html",
        "Methods.html",
        "Events.html",
        "Constructor.html",
        "Operators.html",
        "_overload_",
        "_overloads.html",
    ]

    for pattern in skip_patterns:
        if pattern in filename:
            return None

    # 移除 .html 后缀
    name_without_ext = filename[:-5]

    # 匹配模式: Aveva.{Module}.{SubModule}.{ClassName}
    # 或: Aveva.{Module}.{SubModule}.{ClassName}.{MemberName}

    parts = name_without_ext.split(".")

    if len(parts) < 3:
        return None

    # 确定命名空间和类名
    # 策略: 最后一部分通常是类名或成员名
    # 倒数第二部分是类名(如果有成员)

    if len(parts) >= 4:
        # 可能是: Namespace.Class.Member
        # 或者: Namespace.SubNamespace.Class

        # 检查最后两部分是否像成员名(首字母大写但很短,或是属性/方法名)
        last_part = parts[-1]
        second_last = parts[-2]

        # 启发式判断: 如果最后一部分看起来像成员(动词、名词、形容词)
        # 而倒数第二部分看起来像类名(更长、更复杂)
        if is_likely_member_name(last_part):
            namespace = ".".join(parts[:-2])
            class_name = second_last
            member_name = last_part
        else:
            namespace = ".".join(parts[:-1])
            class_name = last_part
            member_name = None
    else:
        namespace = ".".join(parts[:-1])
        class_name = parts[-1]
        member_name = None

    return {
        "namespace": namespace,
        "class": class_name,
        "member": member_name,
        "filename": filename,
    }


def is_likely_member_name(name: str) -> bool:
    """判断字符串是否可能是成员名而非类名"""
    # 常见的成员名模式
    member_indicators = [
        "Get",
        "Set",
        "Add",
        "Remove",
        "Create",
        "Equals",
        "ToString",
        "Clone",
        "Copy",
        "Move",
        "Rotate",
        "Scale",
        "Intersects",
        "Contains",
        "IsValid",
        "IsModified",
        "IsSynchronized",
        "Count",
        "Length",
        "Width",
        "Height",
        "Radius",
        "Position",
        "Orientation",
        "Value",
        "Text",
        "Caption",
        "Enabled",
        "Visible",
        "Checked",
        "Selected",
    ]

    # 如果以这些词开头或包含这些词,可能是成员
    for indicator in member_indicators:
        if name.startswith(indicator) or name == indicator:
            return True

    # 如果全是大写+数字,可能是常量
    if re.match(r"^[A-Z][A-Z0-9_]*$", name):
        return True

    # 如果是驼峰命名且较短,可能是属性
    if len(name) <= 15 and name[0].isupper() and any(c.islower() for c in name[1:]):
        # 进一步检查是否是常见属性名
        common_props = [
            "Name",
            "Type",
            "Key",
            "Tag",
            "Image",
            "Shortcut",
            "Tooltip",
            "Command",
            "Category",
            "Description",
            "Assembly",
            "IsStarted",
        ]
        if name in common_props:
            return True

    return False


def determine_module_from_namespace(namespace: str) -> str:
    """根据命名空间确定所属模块"""
    module_mapping = {
        "Aveva.ApplicationFramework": "ApplicationFramework",
        "Aveva.ApplicationFramework.Presentation": "Presentation",
        "Aveva.Pdms.Database": "Database",
        "Aveva.Pdms.Design": "Design",
        "Aveva.Pdms.Piping": "Piping",
        "Aveva.Pdms.Piping.Fabrication": "Piping",
        "Aveva.Pdms.Maths.Geometry": "Geometry",
        "Aveva.Pdms.Graphics": "Graphics",
        "Aveva.Pdms.Shared": "Shared",
        "Aveva.Pdms.Utilities": "Utilities",
        "Aveva.Pdms.Standalone": "Standalone",
    }

    for ns_prefix, module in module_mapping.items():
        if namespace.startswith(ns_prefix):
            return module

    return "Unknown"


def scan_directory(directory: str) -> List[Dict]:
    """扫描目录,提取所有类的信息"""
    classes = {}

    if not os.path.exists(directory):
        print(f"Warning: Directory not found: {directory}")
        return classes

    for filename in os.listdir(directory):
        if not filename.endswith(".html"):
            continue

        file_path = os.path.join(directory, filename)

        # 解析文件名
        parsed = parse_filename(filename)
        if not parsed:
            continue

        # 跳过成员级别的文件,只处理类级别
        if parsed["member"]:
            continue

        # 提取 HTML 内容
        title, description = extract_html_info(file_path)

        # 确定模块
        module = determine_module_from_namespace(parsed["namespace"])

        # 构建类信息
        class_key = parsed["class"]

        if class_key not in classes:
            classes[class_key] = {
                "file": filename,
                "module": module,
                "namespace": parsed["namespace"],
                "description": description if description else title,
                "path": os.path.relpath(file_path, start=os.path.dirname(os.path.dirname(directory))),
            }

    return classes


def generate_class_lookup(all_classes: Dict) -> Dict:
    """生成类查找表"""
    # 按模块分组
    lookup = {}

    for class_name, info in sorted(all_classes.items()):
        lookup[class_name] = {
            "file": info["file"],
            "module": info["module"],
            "namespace": info["namespace"],
            "description": info["description"][:100],  # 限制描述长度
        }

    return lookup


def generate_module_index(all_classes: Dict) -> Dict:
    """生成模块索引(统计信息)"""
    modules = {}

    for class_name, info in all_classes.items():
        module = info["module"]
        if module not in modules:
            modules[module] = {
                "classes": [],
                "namespace_prefix": info["namespace"].split(".")[0:3],
            }
        modules[module]["classes"].append(class_name)

    # 转换为更简洁的格式
    result = {}
    for module, data in modules.items():
        result[module] = {
            "class_count": len(data["classes"]),
            "sample_classes": data["classes"][:10],  # 只保留前10个作为示例
        }

    return result


def save_json(data: Dict, output_path: str):
    """保存 JSON 文件"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Saved: {output_path} ({len(data)} entries)")


def main():
    """主函数"""
    # 项目根目录
    project_root = Path(__file__).parent.parent

    # CHM 解压目录
    chm_dirs = {
        "ApplicationFramework": project_root / "chm_extract",
        "Database": project_root / "chm_extract_database",
        "Design": project_root / "chm_extract_design",
        "Piping": project_root / "chm_extract_piping",
        "Geometry": project_root / "chm_extract_geometry",
        "Graphics": project_root / "chm_extract_graphics",
        "Shared": project_root / "chm_extract_shared",
        "Utilities": project_root / "chm_extract_utilities",
        "Standalone": project_root / "chm_extract_standalone",
        "Filters": project_root / "chm_extract_filters",
    }

    # 扫描所有目录
    all_classes = {}

    for module_name, dir_path in chm_dirs.items():
        print(f"\nScanning {module_name}...")
        classes = scan_directory(str(dir_path))
        print(f"  Found {len(classes)} classes")

        # 合并到总字典
        for class_name, info in classes.items():
            if class_name not in all_classes:
                all_classes[class_name] = info

    print(f"\nTotal unique classes: {len(all_classes)}")

    # 生成类查找表
    class_lookup = generate_class_lookup(all_classes)

    # 保存 class-lookup.json
    lookup_path = (
        project_root
        / ".lingma"
        / "skills"
        / "aveva-apidoc-index"
        / "assets"
        / "class-lookup.json"
    )
    save_json(class_lookup, str(lookup_path))

    # 生成模块索引统计
    module_index = generate_module_index(all_classes)

    # 保存 module-stats.json (供参考)
    stats_path = (
        project_root
        / ".lingma"
        / "skills"
        / "aveva-apidoc-index"
        / "assets"
        / "module-stats.json"
    )
    save_json(module_index, str(stats_path))

    # 打印统计信息
    print("\n=== Module Statistics ===")
    for module, stats in sorted(module_index.items()):
        print(f"{module:30s}: {stats['class_count']:4d} classes")

    print("\nDone! Class lookup table updated.")


if __name__ == "__main__":
    main()
