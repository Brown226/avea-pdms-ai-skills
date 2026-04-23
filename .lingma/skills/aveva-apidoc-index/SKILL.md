---
name: aveva-apidoc-index
description: AVEVA PDMS/E3D API 文档智能检索和路由。当进行 AVEVA PDMS/E3D 二次开发或插件开发时,用于查找正确的 API 模块、类、接口或方法文档。支持按命名空间、类名、功能关键词检索。覆盖 10 个模块共 982 个类。Use when: (1) 需要查阅 AVEVA PDMS/E3D API 文档, (2) 不确定使用哪个模块, (3) 查找特定类或方法的用法, (4) 了解 AVEVA ApplicationFramework 架构, (5) 开发 PDMS/E3D 插件需要参考官方文档, (6) 需要使用 Graphics/Shared/Utilities/Standalone 模块。
version: 1.1.0
---

# AVEVA PDMS API 文档索引

## 用途

本 Skill 提供 AVEVA PDMS 官方 API 文档的智能检索和路由功能,帮助 AI 助手在 PDMS 二次开发任务中快速定位准确的 API 文档,避免幻觉和错误信息。

## 何时使用

**主动调用场景:**
- 用户提到 "AVEVA"、"PDMS"、"PML"、"二次开发"、"插件开发" 等关键词
- 用户询问 AVEVA 相关的类、方法、接口如何使用
- 用户需要编写 PDMS 插件代码但不确定 API
- 用户报告 PDMS 开发中的错误或异常行为

**被动调用场景:**
- 其他 PDMS 相关 Skills 需要查询具体 API 细节
- 生成 PDMS 代码前需要确认 API 签名

## 可用模块索引

### 核心框架模块

| 模块名称 | CHM 文件 | 主要功能 | 典型场景 |
|---------|---------|---------|---------|
| **ApplicationFramework** | `Aveva.ApplicationFramework.chm` | 插件框架、服务管理、设置管理 | 开发 PDMS 插件、扩展功能、服务注册 |
| **Presentation** | (包含在 ApplicationFramework 中) | UI 组件、命令系统、窗口管理 | 创建工具栏、菜单、自定义窗口、命令按钮 |

### PDMS 核心模块

| 模块名称 | CHM 文件 | 主要功能 | 典型场景 |
|---------|---------|---------|---------|
| **PDMS Core** | `Aveva.Pdms.chm` | PDMS 核心对象、元素管理 | 访问 PDMS 数据库元素、遍历模型树 |
| **Database** | `Aveva.Pdms.Database.chm` | 数据库访问、事务管理、过滤器 | 查询元素属性、执行数据库操作、过滤选择集 |
| **Database.Filters** | `Aveva.Pdms.Database.Filters.chm` | 高级过滤、条件查询 | 复杂条件筛选元素、组合过滤器 |
| **Design** | `Aveva.Pdms.Design.chm` | 设计模块 API、设备建模 | 创建设备、管道、结构等设计元素 |
| **Piping** | `Aveva.Pdms.Piping.chm` | 管道专业 API | 管道布线、管件操作、ISO 图生成 |
| **Graphics** | `Aveva.Pdms.Graphics.chm` | 图形渲染、视图控制 | 自定义图形显示、视图操作 |
| **Maths.Geometry** | `Aveva.Pdms.Maths.Geometry.chm` | 几何计算、向量运算 | 位置计算、碰撞检测、几何变换 |
| **Shared** | `Aveva.Pdms.Shared.chm` | 共享工具类、通用功能 | 字符串处理、单位转换、通用工具 |
| **Utilities** | `Aveva.Pdms.Utilities.chm` | 实用工具、辅助函数 | 日志记录、配置读取、文件操作 |
| **Standalone** | `Aveva.Pdms.Standalone.chm` | 独立运行环境 | 离线开发、测试环境配置 |

## 使用方法

### 1. 按命名空间检索

如果用户提到具体的命名空间(如 `Aveva.ApplicationFramework.Presentation`),直接加载对应模块:

```
示例: "如何使用 CommandManager?"
→ 加载 ApplicationFramework 模块
→ 搜索 Presentation.CommandManager 相关文档
```

### 2. 按类名检索

如果用户提供类名,使用快速查找表定位:

```
示例: "AddinManager 的 StartAddins 方法怎么用?"
→ 查找 class-lookup.json 定位到 AddinManager
→ 读取 Aveva.ApplicationFramework.AddinManager.html
→ 读取 Aveva.ApplicationFramework.AddinManagerMembers.html
```

### 3. 按功能关键词检索

根据用户描述的功能需求,匹配对应模块:

```
示例: "我想创建一个工具栏按钮"
→ 关键词: 工具栏、按钮
→ 匹配模块: Presentation (ButtonTool, CommandBar)
→ 读取相关文档
```

### 4. 不确定时使用 AskUserQuestion

如果无法确定用户需要哪个模块,提供选项让用户选择:

```markdown
请问您需要查阅哪个模块的文档?
- ApplicationFramework (插件框架、UI 组件)
- PDMS Database (数据库访问、元素查询)
- PDMS Design (设计建模)
- PDMS Piping (管道专业)
- 其他(请说明)
```

## 文档读取策略

### 优先级顺序

1. **主页面**: `{ClassName}.html` - 类的概述和基本信息
2. **成员列表**: `{ClassName}Members.html` - 所有属性、方法、事件列表
3. **具体成员**: `{ClassName}.{MemberName}.html` - 单个成员的详细说明
4. **层次结构**: `{Namespace}Hierarchy.html` - 理解继承关系

### Token 优化

- 只读取与用户需求相关的文档,不要一次性加载所有文件
- 对于大型成员列表,优先读取 Properties/Methods/Events 分类页面
- 使用 Grep 工具在 HTML 文件中搜索特定关键词

## 常见开发场景映射

| 用户需求 | 推荐模块 | 关键类/接口 |
|---------|---------|-----------|
| 创建 PDMS 插件 | ApplicationFramework | `Addin`, `IAddin`, `AddinManager` |
| 添加工具栏按钮 | Presentation | `ButtonTool`, `Command`, `CommandBar` |
| 查询 PDMS 元素 | Database | `DbElement`, `Db`, `DbAttribute` |
| 创建设备模型 | Design | `Aid` (通过 Database 模块的 DbElement) |
| 管道布线 | Piping | 通过 Database 模块操作 Pipe/Branch 元素 |
| 管道下料分析 | Piping | `PipePieceManager`, `PipeSpoolManager`, `FabricationMachineManager` |
| 几何计算 | Geometry | `D2Angle`, `D2Arc`, Position, Vector |
| 读写配置 | ApplicationFramework | `SettingsManager`, `SettingsGroup` |
| 自定义窗口 | Presentation | `DockedWindow`, `MdiWindow`, `WindowManager` |
| 自定义颜色/绘图 | Graphics | `Colour`, `ColourTable`, `DrawList` |
| 剪贴板操作 | Shared | `Clipboard`, `CurrentElementChangedEventArgs` |
| 执行 PML 命令 | Utilities | `CommandLine`, `Messaging` |
| 离线运行 | Standalone | `PdmsStandalone` |

## 注意事项

1. **版本兼容性**: 这些文档基于 2007 年版本,部分 API 可能已过时
2. **.NET 版本**: 基于 .NET Framework 1.1/2.0,注意与现代 .NET 的差异
3. **线程安全**: 文档明确指出静态成员线程安全,实例成员不保证
4. **抽象类**: 很多类是 abstract 的,需要继承后使用(如 `Command`, `CommandExecutor`)

## 相关 Skills

- `aveva-appframework-core`: ApplicationFramework 详细用法和代码示例
- `aveva-pdms-database`: 数据库操作最佳实践（元素查询、属性读写）
- `aveva-pdms-design`: 设计模块开发指南（设备建模）
- `aveva-pdms-piping`: 管道专业开发技巧（管道操作、下料分析）
- `aveva-pdms-geometry`: 几何计算库使用（角度、弧线、向量）
- `aveva-pdms-utilities`: 实用工具（PML 命令执行、消息处理）**[新增]**
- `aveva-pdms-shared`: 共享组件（剪贴板、事件通知）**[新增]**
- `aveva-pdms-graphics`: 图形渲染（颜色管理、绘图列表）**[新增]**

## 示例工作流

**用户请求**: "帮我写一个 PDMS 插件,添加一个按钮来查询当前选中的管道"

**AI 工作流**:
1. 调用 `aveva-apidoc-index` 确定需要的模块:
   - 插件框架 → ApplicationFramework
   - 按钮 UI → Presentation
   - 管道查询 → Database + Piping
2. 读取相关文档:
   - `Aveva.ApplicationFramework.Addin.html`
   - `Aveva.ApplicationFramework.Presentation.ButtonTool.html`
   - `Aveva.Pdms.Database.Element.html`
   - `Aveva.Pdms.Piping.Pipe.html`
3. 基于文档生成准确的代码
