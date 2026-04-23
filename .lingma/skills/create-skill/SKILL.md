---
name: create-skill
description: 创建符合规范的新Skill。帮助用户快速创建标准化的Skill文件结构，包括SKILL.md、资源文件和配置。Use when: (1) 用户需要创建新的skill，(2) 用户提到"创建skill"、"新建skill"、"添加skill"等关键词，(3) 用户需要为某个功能模块创建开发指南，(4) 需要生成标准化的skill模板。
version: 1.0.0
---

# Skill 创建工具

## 概述

本 Skill 提供标准化的 Skill 创建功能，帮助用户快速生成符合规范的 Skill 文件结构，确保新创建的 Skill 遵循最佳实践和统一格式。

## 何时使用

**主动调用场景:**
- 用户明确要求创建新的 skill
- 用户提到 "创建 skill"、"新建 skill"、"添加 skill" 等关键词
- 用户需要为某个功能模块创建开发指南
- 用户询问如何创建 skill

**被动调用场景:**
- 其他 Skills 需要创建子 skill
- 需要扩展现有功能模块

## Skill 规范说明

### 1. 目录结构

每个 Skill 必须遵循以下目录结构：

```
.lingma/skills/{skill-name}/
├── SKILL.md              # 必需：Skill 定义文件
└── assets/               # 可选：资源文件目录
    ├── *.json           # JSON 配置文件
    ├── *.md             # 辅助文档
    └── *.txt            # 其他资源
```

### 2. SKILL.md 文件结构

SKILL.md 文件必须包含以下部分：

#### 2.1 YAML 元数据头部

```markdown
---
name: {skill-name}
description: {清晰的描述，包含触发条件}
version: 1.0.0
depends_on:
  - {dependency-skill-1}
  - {dependency-skill-2}
---
```

**字段说明:**
- `name`: Skill 的唯一标识符，使用小写字母和连字符（如 `my-skill-name`）
- `description`: 详细描述，必须包含 "Use when:" 后跟触发场景列表
- `version`: 版本号，格式为 `major.minor.patch`
- `depends_on`: 可选，依赖的其他 Skills 列表

#### 2.2 内容结构

SKILL.md 正文应包含以下部分（按顺序）：

1. **标题**: `# {Skill 名称}`
2. **概述**: `## 概述` - 简要说明 Skill 的用途
3. **何时使用**: `## 何时使用` - 列出主动和被动调用场景
4. **核心概念**: `## 核心概念` - 解释关键类、接口或概念
5. **使用方法**: `## 使用方法` - 详细步骤和示例
6. **代码示例**: `## 代码示例` - 完整可运行的示例
7. **最佳实践**: `## 最佳实践` - 推荐和避免的做法
8. **常见问题排查**: `## 常见问题排查` - 问题诊断和解决
9. **相关 Skills**: `## 相关 Skills` - 依赖和关联的 Skills

### 3. 命名规范

- **Skill 名称**: 使用小写字母、数字和连字符
  - ✅ 正确: `aveva-pdms-database`, `my-custom-skill`
  - ❌ 错误: `MySkill`, `my_skill`, `mySkill`

- **目录名称**: 与 Skill 名称保持一致
  - Skill 名为 `aveva-pdms-database` → 目录为 `.lingma/skills/aveva-pdms-database/`

- **描述格式**: 必须包含触发条件
  - 格式: `{功能描述}。Use when: (1) {场景1}, (2) {场景2}, ...`

## 创建流程

### 步骤 1: 收集信息

在创建 Skill 前，需要收集以下信息：

1. **Skill 名称**: 唯一标识符
2. **功能描述**: 这个 Skill 做什么
3. **触发场景**: 什么时候应该使用这个 Skill
4. **核心功能**: 主要功能点列表
5. **依赖 Skills**: 需要依赖的其他 Skills
6. **代码示例**: 是否需要代码示例
7. **资源文件**: 是否需要 JSON、MD 等资源文件

### 步骤 2: 生成目录结构

```bash
# 创建 Skill 目录
mkdir -p .lingma/skills/{skill-name}

# 如果需要资源文件
mkdir -p .lingma/skills/{skill-name}/assets
```

### 步骤 3: 生成 SKILL.md

使用以下模板生成 SKILL.md 文件：

```markdown
---
name: {skill-name}
description: {功能描述}。Use when: (1) {场景1}, (2) {场景2}, (3) {场景3}。
version: 1.0.0
depends_on:
  - {dependency-1}
  - {dependency-2}
---

# {Skill 显示名称}

## 概述

{详细说明 Skill 的用途和价值}

## 何时使用

**主动调用场景:**
- {场景描述 1}
- {场景描述 2}

**被动调用场景:**
- {场景描述 3}
- {场景描述 4}

## 核心概念

### 1. {概念名称}

{概念说明}

**关键类/接口:**
- `{ClassName1}` - {说明}
- `{ClassName2}` - {说明}

## 使用方法

### 步骤 1: {步骤名称}

{详细说明}

```{language}
{代码示例}
```

### 步骤 2: {步骤名称}

{详细说明}

## 代码示例

### 示例 1: {示例名称}

```{language}
{完整代码}
```

**说明:**
- {要点 1}
- {要点 2}

## 最佳实践

### ✅ 推荐做法

1. **{推荐标题}**
   ```{language}
   {代码示例}
   ```

### ❌ 避免的做法

1. **{避免标题}**
   - {原因说明}

## 常见问题排查

### 问题 1: {问题描述}

**症状**: {症状描述}

**排查步骤**:
1. {步骤 1}
2. {步骤 2}

**解决方案**:
```{language}
{解决代码}
```

## 相关 Skills

- `{skill-1}`: {说明}
- `{skill-2}`: {说明}
```

### 步骤 4: 创建资源文件（可选）

如果需要资源文件，在 `assets/` 目录下创建：

**JSON 配置文件示例:**
```json
{
  "key": "value",
  "items": [
    {"name": "item1", "value": "value1"},
    {"name": "item2", "value": "value2"}
  ]
}
```

### 步骤 5: 验证 Skill

创建完成后，验证以下内容：

- [ ] 目录结构正确
- [ ] SKILL.md 文件存在
- [ ] YAML 元数据格式正确
- [ ] name 字段与目录名一致
- [ ] description 包含 "Use when:" 触发条件
- [ ] version 格式正确
- [ ] 所有必需的内容部分都存在
- [ ] 代码示例可以运行
- [ ] 相关 Skills 存在（如果有依赖）

## 快速创建模板

### 模板 1: 基础 Skill 模板

适用于简单的指导型 Skill：

```markdown
---
name: {skill-name}
description: {描述}。Use when: (1) {场景1}, (2) {场景2}。
version: 1.0.0
---

# {Skill 名称}

## 概述

{概述内容}

## 何时使用

**主动调用场景:**
- {场景1}
- {场景2}

## 使用方法

{使用说明}

## 相关 Skills

- {相关 skill}
```

### 模板 2: API 文档 Skill 模板

适用于 API 文档型 Skill：

```markdown
---
name: {module-name}-api
description: {模块名称} API 文档和开发指南。Use when: (1) 使用 {模块名称} API, (2) 查询 {模块名称} 类和方法, (3) {模块名称} 开发问题。
version: 1.0.0
depends_on:
  - api-index
---

# {模块名称} API 指南

## 概述

提供 {模块名称} 的详细 API 文档和使用指南。

## 核心类

| 类名 | 功能 | 使用场景 |
|-----|------|---------|
| {Class1} | {功能} | {场景} |
| {Class2} | {功能} | {场景} |

## 快速开始

### 示例 1: {示例名称}

```{language}
{代码}
```

## API 参考

使用 `api-index` Skill 查阅:
- `{Namespace.Class1}.html`
- `{Namespace.Class2}.html`

## 相关 Skills

- `api-index`: API 文档检索
```

### 模板 3: 工具型 Skill 模板

适用于工具功能型 Skill：

```markdown
---
name: {tool-name}
description: {工具功能描述}。Use when: (1) 需要{功能1}, (2) 需要{功能2}。
version: 1.0.0
---

# {工具名称}

## 概述

{工具说明}

## 功能列表

1. **{功能1}**: {说明}
2. **{功能2}**: {说明}

## 使用示例

### 示例 1: {示例名称}

```{language}
{代码}
```

## 配置选项

| 选项 | 类型 | 默认值 | 说明 |
|-----|------|--------|------|
| {option1} | {type} | {default} | {desc} |

## 相关 Skills

- {相关 skill}
```

## 最佳实践

### ✅ 推荐做法

1. **清晰的触发条件**
   - description 必须包含明确的 "Use when:" 条件
   - 列出至少 2-3 个常见触发场景

2. **完整的文档结构**
   - 包含所有必需的内容部分
   - 提供可运行的代码示例
   - 添加最佳实践和常见问题

3. **合理的依赖关系**
   - 只依赖真正需要的 Skills
   - 避免循环依赖
   - 在 "相关 Skills" 中说明依赖原因

4. **版本管理**
   - 初始版本为 1.0.0
   - 重大更新增加 major 版本
   - 新功能增加 minor 版本
   - Bug 修复增加 patch 版本

5. **资源文件组织**
   - JSON 文件用于结构化数据
   - MD 文件用于补充文档
   - 使用清晰的文件命名

### ❌ 避免的做法

1. **不要创建过于通用的 Skill**
   - 每个 Skill 应该有明确的职责
   - 避免一个 Skill 做太多事情

2. **不要省略必需的部分**
   - 概述、何时使用、使用方法是必需的
   - 即使简单也要包含这些部分

3. **不要使用模糊的描述**
   - 避免类似 "一个有用的工具" 这样的描述
   - 明确说明功能和用途

4. **不要忽略依赖关系**
   - 如果使用了其他 Skill 的功能，必须声明依赖
   - 在 depends_on 中列出所有依赖

## 常见问题排查

### 问题 1: Skill 未被识别

**症状**: 创建的 Skill 没有被系统识别

**排查步骤**:
1. 检查目录是否在 `.lingma/skills/` 下
2. 确认 SKILL.md 文件存在且格式正确
3. 验证 YAML 元数据格式
4. 检查 name 字段是否与目录名一致

### 问题 2: YAML 格式错误

**症状**: Skill 加载失败，提示 YAML 错误

**排查步骤**:
1. 确保 YAML 头部用 `---` 包围
2. 检查缩进是否正确（使用空格，不用 Tab）
3. 验证字段名拼写正确
4. 确认列表项格式正确（使用 `-` 前缀）

### 问题 3: 依赖 Skill 不存在

**症状**: 提示依赖的 Skill 未找到

**排查步骤**:
1. 检查 depends_on 中的 Skill 名称拼写
2. 确认依赖的 Skill 已创建
3. 验证依赖 Skill 的目录存在

## 示例：创建一个完整的 Skill

### 需求

创建一个 "数据验证 Skill"，用于验证用户输入数据。

### 实施步骤

**步骤 1: 创建目录**
```bash
mkdir -p .lingma/skills/data-validator
```

**步骤 2: 创建 SKILL.md**
```markdown
---
name: data-validator
description: 数据验证工具，提供常见数据格式的验证功能。Use when: (1) 需要验证用户输入数据, (2) 需要检查数据格式, (3) 需要实现数据校验逻辑。
version: 1.0.0
---

# 数据验证工具

## 概述

提供标准化的数据验证功能，支持常见数据格式的验证，包括邮箱、电话、日期、数字等。

## 何时使用

**主动调用场景:**
- 用户需要验证输入数据格式
- 用户提到 "验证"、"校验"、"检查数据" 等关键词
- 用户需要实现表单验证

**被动调用场景:**
- 其他 Skills 需要验证数据
- 处理用户输入前需要校验

## 核心概念

### 1. 验证器模式

采用验证器模式，每个验证器负责一种数据类型的验证。

**关键方法:**
- `validate(value)` - 验证值是否合法
- `getErrorMessage()` - 获取错误信息

## 使用方法

### 步骤 1: 选择验证器

根据数据类型选择合适的验证器：

| 数据类型 | 验证器 | 说明 |
|---------|--------|------|
| 邮箱 | EmailValidator | 验证邮箱格式 |
| 电话 | PhoneValidator | 验证电话号码 |
| 日期 | DateValidator | 验证日期格式 |
| 数字 | NumberValidator | 验证数字范围 |

### 步骤 2: 执行验证

```python
# 创建验证器
validator = EmailValidator()

# 执行验证
if validator.validate(user_input):
    print("验证通过")
else:
    print(f"验证失败: {validator.getErrorMessage()}")
```

## 代码示例

### 示例 1: 邮箱验证

```python
import re

class EmailValidator:
    def __init__(self):
        self.pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        self.error_message = ""
    
    def validate(self, email):
        if not email:
            self.error_message = "邮箱不能为空"
            return False
        
        if not re.match(self.pattern, email):
            self.error_message = "邮箱格式不正确"
            return False
        
        return True
    
    def getErrorMessage(self):
        return self.error_message

# 使用示例
validator = EmailValidator()
print(validator.validate("user@example.com"))  # True
print(validator.validate("invalid-email"))     # False
```

### 示例 2: 组合验证

```python
class CompositeValidator:
    def __init__(self):
        self.validators = []
    
    def addValidator(self, validator):
        self.validators.append(validator)
    
    def validate(self, value):
        for validator in self.validators:
            if not validator.validate(value):
                return False
        return True

# 使用示例
composite = CompositeValidator()
composite.addValidator(RequiredValidator())
composite.addValidator(EmailValidator())

if composite.validate(user_input):
    print("验证通过")
```

## 最佳实践

### ✅ 推荐做法

1. **提供清晰的错误信息**
   ```python
   self.error_message = "邮箱格式不正确，请使用 example@domain.com 格式"
   ```

2. **支持自定义验证规则**
   ```python
   validator = NumberValidator(min_value=0, max_value=100)
   ```

3. **组合多个验证器**
   - 使用 CompositeValidator 组合多个验证规则
   - 按顺序执行验证

### ❌ 避免的做法

1. **不要硬编码错误信息**
   - 支持国际化
   - 允许自定义错误信息

2. **不要忽略边界情况**
   - 空值、None、特殊字符等
   - 提供合理的默认处理

## 常见问题排查

### 问题 1: 验证器不生效

**症状**: 验证总是返回 True

**排查步骤**:
1. 检查 validate 方法是否正确实现
2. 确认正则表达式或验证逻辑正确
3. 测试边界情况

### 问题 2: 错误信息不清晰

**症状**: 用户不知道如何修正错误

**解决方案**:
- 提供具体的错误原因
- 给出正确的格式示例
- 支持多语言错误信息

## 相关 Skills

- `form-handler`: 表单处理
- `error-handler`: 错误处理
```

**步骤 3: 验证创建结果**
```bash
# 检查目录结构
ls -la .lingma/skills/data-validator/

# 验证 SKILL.md 格式
head -20 .lingma/skills/data-validator/SKILL.md
```

## 相关 Skills

- `aveva-apidoc-index`: API 文档索引（参考其结构）
- `aveva-appframework-core`: 应用框架 Skill（参考其结构）
