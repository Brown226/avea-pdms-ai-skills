# AVEVA PDMS Skills 项目

## 项目简介

本项目是一套完整的 AVEVA PDMS/E3D 开发辅助 Skills 系统，帮助 AI 助手基于官方 API 文档生成准确的代码，避免幻觉和错误信息。

## 主要功能

### 1. 智能API文档检索
- 10个PDMS模块的完整索引
- 982个类的快速查找表
- 按命名空间、类名、关键词智能检索

### 2. 标准化开发指南
- 插件开发最佳实践
- 数据库操作规范
- 管道专业开发技巧
- 几何计算库使用方法

### 3. Skill创建工具
- 标准化的Skill模板
- 自动化创建流程
- 完整的验证机制

## Skills 列表

### 工具 Skills
- **create-skill**: 创建符合规范的新Skill

### 核心 Skills
- **aveva-apidoc-index**: API文档智能检索和路由
- **aveva-appframework-core**: ApplicationFramework开发指南

### 专业模块 Skills
- **aveva-pdms-database**: 数据库操作（338个类）
- **aveva-pdms-design**: 设计模块（设备建模）
- **aveva-pdms-piping**: 管道专业（管道操作、下料分析）
- **aveva-pdms-geometry**: 几何计算（190个类）
- **aveva-pdms-graphics**: 图形渲染（23个类）
- **aveva-pdms-shared**: 共享组件（42个类）
- **aveva-pdms-utilities**: 实用工具（55个类）

## 项目结构

```
.
├── .lingma/skills/          # Skills定义目录
│   ├── create-skill/        # Skill创建工具
│   ├── aveva-apidoc-index/  # API文档索引
│   ├── aveva-appframework-core/
│   ├── aveva-pdms-database/
│   ├── aveva-pdms-design/
│   ├── aveva-pdms-piping/
│   ├── aveva-pdms-geometry/
│   ├── aveva-pdms-graphics/
│   ├── aveva-pdms-shared/
│   └── aveva-pdms-utilities/
├── scripts/                 # 脚本目录
│   └── parse_chm_docs.py   # CHM文档解析脚本
├── chm_extract*/           # HTML文档目录
├── *.chm                   # 原始CHM文档
└── AGENTS.md              # 全局配置文件
```

## 技术栈

- **平台**: AVEVA PDMS/E3D (2007版本)
- **语言**: C# / .NET Framework 1.1/2.0
- **框架**: AVEVA ApplicationFramework
- **文档**: CHM格式API文档（已解压为HTML）

## 快速开始

### 对于AI助手

1. 遇到PDMS相关问题时，首先调用 `aveva-apidoc-index`
2. 根据索引结果，加载对应的模块Skill
3. 查阅具体文档，从 `chm_extract/` 读取HTML文件
4. 基于文档生成代码，确保所有API都有文档支持

### 对于开发者

1. 查阅 `.lingma/skills/README.md` 了解Skills使用方法
2. 使用 `create-skill` 创建新的Skill
3. 运行 `scripts/parse_chm_docs.py` 更新文档索引

## 维护和扩展

### 添加新模块Skill

1. 创建目录：`.lingma/skills/aveva-{module-name}/`
2. 编写 `SKILL.md` 文件
3. 更新 `aveva-apidoc-index` 中的模块索引
4. 在 `class-lookup.json` 中添加类映射

### 更新文档

1. 重新解压CHM到 `chm_extract/`
2. 运行脚本：`python scripts/parse_chm_docs.py`
3. 测试Skills是否正常工作

## 许可证

本项目仅供学习和参考使用。

## 贡献

欢迎贡献新的Skills或改进现有文档！

## 联系方式

如有问题或建议，请提交Issue或Pull Request。

---

**最后更新**: 2026-04-23
