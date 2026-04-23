# AVEVA PDMS Skills 使用指南

## 📖 概述

本目录包含一套完整的 AVEVA PDMS 开发辅助 Skills,帮助 AI 助手基于官方 API 文档生成准确的代码,避免幻觉和错误信息。

## 🗂️ Skills 列表

### 工具 Skills

#### 0. `create-skill` - Skill 创建工具 ⭐⭐⭐⭐⭐

**用途**: 创建符合规范的新Skill，提供标准化的Skill模板和最佳实践

**触发场景**:
- "创建一个新的skill"
- "新建skill"
- "添加skill"
- "如何创建skill"

**功能**:
- 提供标准化的Skill模板
- 自动生成SKILL.md文件结构
- 验证Skill的完整性和规范性
- 包含三种快速创建模板（基础、API文档、工具型）

**示例**:
```
用户: "帮我创建一个数据验证的skill"
AI: [调用 create-skill]
    → 收集需求信息
    → 生成目录结构
    → 创建SKILL.md文件
    → 验证创建结果
    → 返回创建成功的skill
```

---

### 核心 Skills

#### 1. `aveva-apidoc-index` - API 文档智能检索 ⭐⭐⭐⭐⭐

**用途**: 根据用户需求智能定位到正确的 API 文档模块

**触发场景**:
- "AVEVA PDMS 中如何..."
- "查询某个类的使用方法"
- "不确定用哪个 API"
- "查找 XXX 功能的文档"

**功能**:
- 按命名空间检索
- 按类名快速查找
- 按功能关键词匹配
- 提供模块选择引导

**示例**:
```
用户: "我想创建一个工具栏按钮"
AI: [调用 aveva-apidoc-index]
    → 识别关键词: 工具栏、按钮
    → 匹配模块: Presentation
    → 读取: ButtonTool.html, CommandBar.html
    → 生成基于文档的代码
```

---

#### 2. `aveva-appframework-core` - 应用框架开发指南

**用途**: 提供 ApplicationFramework 的详细开发和代码示例

**触发场景**:
- 开发 PDMS 插件
- 创建 UI 组件(按钮、菜单、窗口)
- 实现命令系统
- 管理配置和设置

**包含内容**:
- 插件生命周期管理
- 命令模式实现
- UI 组件使用示例
- 最佳实践和常见问题

---

### 专业模块 Skills

#### 3. `aveva-pdms-database` - 数据库操作 ✅

**用途**: 提供 PDMS 数据库访问和元素操作的详细说明

**包含内容**:
- DbElement 对象访问
- DbAttribute 属性读写
- Filter 过滤器使用
- DatabaseService 事务管理
- 完整的代码示例

#### 4. `aveva-pdms-design` - 设计模块 ✅

**用途**: 提供设计建模(设备、结构)的开发指南

**包含内容**:
- Aid 辅助功能接口
- Equipment 设备建模
- Structure 结构设计
- Component/Primitive 元件操作
- 层次结构管理

#### 5. `aveva-pdms-piping` - 管道专业 ✅

**用途**: 提供管道专业开发和加工制造功能

**包含内容**:
- Pipe/Branch 管道操作
- Fitment/Valve 管件管理
- PipePieceManager 管段管理
- BendingMachineResult 弯管分析
- WeldingMachineResult 焊接分析

#### 6. `aveva-pdms-geometry` - 几何计算 ✅

**用途**: 提供二维/三维几何计算功能

**包含内容**:
- D2Angle 角度计算
- D2Arc 弧线处理
- Position/Orientation 位置方向
- Vector 向量运算
- 距离/交点计算

#### 7. `aveva-pdms-graphics` - 图形渲染 ✅

**用途**: 提供图形渲染和颜色管理功能

**包含内容**:
- Colour 颜色管理
- DrawList 绘图列表
- 图形显示控制
- 视图更新

#### 8. `aveva-pdms-shared` - 共享组件 ✅

**用途**: 提供跨模块共享功能

**包含内容**:
- Clipboard 剪贴板操作
- CurrentElementChanged 事件监听
- DataListing 数据列表

#### 9. `aveva-pdms-utilities` - 实用工具 ✅

**用途**: 提供核心工具功能

**包含内容**:
- CommandLine PML 命令执行
- Messaging 消息系统
- PML 变量访问
- 异常处理

---

## 🚀 快速开始

### 对于 AI 助手

1. **遇到 PDMS 相关问题时**,首先考虑调用 `aveva-apidoc-index`
2. **根据索引结果**,加载对应的模块 Skill
3. **查阅具体文档**,从 `chm_extract/` 读取 HTML 文件
4. **基于文档生成代码**,确保所有 API 都有文档支持

### 对于开发者

当你向 AI 提问时:

**❌ 不好的提问**:
```
"帮我写个 PDMS 插件"
```

**✅ 好的提问**:
```
"帮我写一个 PDMS 插件,功能是:
1. 添加一个工具栏按钮
2. 点击按钮后查询当前选中的管道
3. 显示管道的直径和材质

请使用官方 API 文档确保代码准确。"
```

---

## 📋 Skill 调用流程

```mermaid
graph TD
    A[用户提出 PDMS 开发需求] --> B{AI 分析需求}
    B --> C[调用 aveva-apidoc-index]
    C --> D{确定需要的模块}
    D -->|ApplicationFramework| E[加载 appframework-core Skill]
    D -->|Database| F[加载 pdms-database Skill]
    D -->|Design| G[加载 pdms-design Skill]
    D -->|Piping| H[加载 pdms-piping Skill]
    D -->|Geometry| I[加载 pdms-geometry Skill]
    D -->|Graphics| J[加载 pdms-graphics Skill]
    D -->|Shared| K[加载 pdms-shared Skill]
    D -->|Utilities| L[加载 pdms-utilities Skill]
    E --> M[读取相关 HTML 文档]
    F --> M
    G --> M
    H --> M
    I --> M
    J --> M
    K --> M
    L --> M
    M --> N[基于文档生成代码]
    N --> O[返回给用户]
```

---

## 🔧 维护和扩展

### 添加新模块 Skill

1. 创建目录: `.lingma/skills/aveva-{module-name}/`
2. 编写 `SKILL.md`:
   ```markdown
   ---
   name: aveva-{module-name}
   description: {清晰的触发描述}
   version: 1.0.0
   depends_on:
     - aveva-apidoc-index
   ---

   # {模块名称} 开发指南

   ## 概述
   ## 核心类
   ## 使用示例
   ## 最佳实践
   ```
3. 更新 `aveva-apidoc-index/SKILL.md` 中的模块索引
4. 在 `class-lookup.json` 中添加类映射

### 更新文档

如果 CHM 文档更新:
1. 重新解压 CHM 到 `chm_extract/`
2. 运行脚本更新 `class-lookup.json`
3. 测试 Skills 是否正常工作

---

## 💡 最佳实践

### 1. 始终先查文档

```python
# AI 内部思考流程
if "AVEVA" in user_query or "PDMS" in user_query:
    call_skill("aveva-apidoc-index")
    determine_module()
    read_html_docs()
    generate_code_from_docs()
```

### 2. 明确告知用户使用的 API

```markdown
我将使用以下 AVEVA API:
- Addin 类: https://.../Addin.html
- ButtonTool 类: https://.../ButtonTool.html

基于文档,代码如下:
```csharp
// 代码
```
```

### 3. 不确定时询问用户

```markdown
关于这个功能,有多个可能的实现方式:
1. 使用 Database.Element 直接访问
2. 使用 Filter 进行条件查询

您希望使用哪种方式?或者您有特定的 API 偏好吗?
```

---

## 🐛 故障排查

### 问题: AI 没有调用 Skill

**原因**: 用户提问不够明确

**解决**: 在 AGENTS.md 中强调必须调用的场景

### 问题: 文档找不到

**原因**: 类名拼写错误或文档未解压

**解决**:
1. 检查 `class-lookup.json` 是否有该类
2. 确认 CHM 已正确解压到 `chm_extract/`

### 问题: 生成的代码仍然有误

**原因**: 文档版本过旧或理解偏差

**解决**:
1. 让用户提供实际错误信息
2. 对照文档再次检查
3. 必要时请求用户提供更多上下文

---

## 📊 效果评估

### 成功指标

- ✅ 代码中使用的类和方法都能在文档中找到
- ✅ 不再出现臆造的 API
- ✅ 用户反馈准确率提升
- ✅ 减少"这个类不存在"的错误

### 持续改进

- 收集常见错误案例
- 补充更多代码示例
- 优化模块匹配规则
- 添加更多专业模块 Skills

---

## 🤝 贡献指南

欢迎贡献新的 Skills 或改进现有文档!

**贡献步骤**:
1. Fork 项目
2. 创建新的 Skill 或修改
3. 测试效果
4. 提交 Pull Request

---

**维护者**: PDMS 开发团队
**最后更新**: 2026-04-23
