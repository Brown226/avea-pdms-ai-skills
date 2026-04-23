# AVEVA PDMS 开发助手配置

## 项目概述

本项目用于 AVEVA PDMS (Plant Design Management System) 的二次开发和插件扩展。

## 技术栈

- **平台**: AVEVA PDMS (2007 版本)
- **语言**: C# / .NET Framework 1.1/2.0
- **框架**: AVEVA ApplicationFramework
- **文档**: CHM 格式 API 文档(已解压为 HTML)

## 核心技能 (Skills)

在进行 PDMS 开发时,**必须**使用以下 Skills 确保代码准确性:

### 1. `aveva-apidoc-index` - API 文档检索 (首要)

**何时使用:**
- 任何涉及 AVEVA PDMS API 的查询
- 不确定使用哪个类或方法
- 需要确认 API 签名或参数

**示例触发:**
- "如何查询 PDMS 中的管道?"
- "AddinManager 怎么用?"
- "创建一个工具栏按钮"

### 2. `aveva-appframework-core` - 应用框架开发

**何时使用:**
- 开发 PDMS 插件(继承 Addin)
- 创建 UI 组件(按钮、菜单、窗口)
- 实现命令系统(Command/CommandExecutor)
- 管理应用程序设置

### 3. 其他模块 Skills (按需使用)

- `aveva-pdms-database`: 数据库访问和元素查询
- `aveva-pdms-design`: 设计建模(设备、结构)
- `aveva-pdms-piping`: 管道专业开发
- `aveva-pdms-geometry`: 几何计算
- `aveva-pdms-graphics`: 图形渲染和颜色管理
- `aveva-pdms-shared`: 剪贴板和事件处理
- `aveva-pdms-utilities`: PML 命令和消息系统

## 开发工作流

### 标准流程

1. **需求分析**: 理解用户想要实现的功能
2. **文档检索**: 调用 `aveva-apidoc-index` 确定需要的 API 模块
3. **查阅文档**: 读取相关 HTML 文档了解 API 用法
4. **代码生成**: 基于官方文档生成准确代码
5. **验证检查**: 确认使用的类和方法在文档中存在

### 示例对话

**用户**: "帮我写一个插件,添加按钮来查询选中元素的属性"

**AI 应该:**
1. ✅ 调用 `aveva-apidoc-index` 确定模块:
   - ApplicationFramework (插件框架)
   - Presentation (按钮 UI)
   - Database (元素查询)
2. ✅ 读取相关文档:
   - `Aveva.ApplicationFramework.Addin.html`
   - `Aveva.ApplicationFramework.Presentation.ButtonTool.html`
   - `Aveva.Pdms.Database.Element.html`
3. ✅ 基于文档生成代码
4. ❌ **不要**凭空编造 API

## 重要注意事项

### ⚠️ 避免幻觉

由于 AVEVA PDMS 是专有系统,通用 AI 模型缺乏相关知识。**必须**:
- 始终基于提供的 CHM 文档生成代码
- 不确定的 API 先查文档再使用
- 不要臆测类名、方法名或参数

### 📚 文档位置

- **解压目录**: `chm_extract/`
- **原始 CHM**: 当前目录下的 `.chm` 文件
- **Skill 索引**: `.lingma/skills/aveva-apidoc-index/`

### 🔍 快速查找

如果用户提供类名,直接查找:
```
chm_extract/Aveva.{Namespace}.{ClassName}.html
chm_extract/Aveva.{Namespace}.{ClassName}Members.html
```

## 常见开发任务映射

| 任务 | 所需模块 | 关键类 |
|-----|---------|-------|
| 创建插件 | ApplicationFramework | `Addin`, `AddinManager` |
| 添加工具栏 | Presentation | `ButtonTool`, `CommandBar`, `Command` |
| 查询元素 | Database | `Element`, `Database`, `Filter` |
| 创建设备 | Design | `Equipment`, `Component` |
| 管道操作 | Piping | `Pipe`, `Branch`, `Fitment` |
| 几何计算 | Maths.Geometry | `Vector`, `Position` |
| 读写配置 | ApplicationFramework | `SettingsManager` |
| 自定义窗口 | Presentation | `DockedWindow`, `WindowManager` |

## 代码风格约定

- 使用 C# 传统命名(PascalCase)
- 遵循 .NET Framework 2.0 语法(不使用现代 C# 特性)
- 添加必要的 using 语句
- 包含错误处理 try-catch
- 注释说明关键步骤

## 测试建议

由于 PDMS 需要特定运行环境:
- 优先保证编译通过(语法正确)
- 逻辑正确性依赖文档准确性
- 建议用户在 PDMS 环境中测试

## 相关资源

- **官方文档**: `chm_extract/` 目录
- **Skill 集合**: `.lingma/skills/` 目录
- **示例项目**: (如果有) `projects/` 目录

---

**最后更新**: 2026-04-23
**维护者**: PDMS 开发团队
