---
name: aveva-pdms-database
description: AVEVA PDMS/E3D 数据库访问和操作指南。提供元素查询、属性读写、过滤器使用、事务管理等核心数据库功能的详细说明和代码示例。Use when: (1) 需要查询或遍历 PDMS/E3D 数据库元素, (2) 读取或修改元素属性, (3) 使用过滤器筛选元素集合, (4) 管理数据库事务和锁, (5) 执行 Savework/Undo/Redo 操作, (6) 开发数据库相关的插件功能。
version: 1.0.0
depends_on:
  - aveva-apidoc-index
---

# AVEVA PDMS Database 模块开发指南

## 概述

`Aveva.Pdms.Database` 命名空间提供了访问和操作 PDMS 数据库的核心 API。这是 PDMS 二次开发中最常用的模块,用于查询元素、读写属性、执行过滤等操作。

**文档位置**: `chm_extract_database/`
**主命名空间文件**: `Aveva.Pdms.Database.html`

## 核心类索引

### 1. Db - 数据库会话类

**文件**: `Aveva.Pdms.Database.Db.html`

**用途**: 提供当前打开的数据库会话信息,是所有数据库操作的入口点。

**关键功能**:
- 获取当前 CE(Current Element)
- 访问 DB 元数据
- 检查数据库状态

**典型用法**:
```csharp
using Aveva.Pdms.Database;

// 获取当前数据库会话
Db currentDb = Db.CurrentSession;

// 获取当前元素(CE)
DbElement ce = currentDb.CurrentElement;

// 检查数据库是否打开
if (currentDb.IsValid)
{
    // 执行数据库操作
}
```

---

### 2. DbElement - 数据库元素类

**文件**: `Aveva.Pdms.Database.DbElement.html`

**用途**: 表示 PDMS 数据库中的一个元素(如管道、设备、结构等),是所有元素操作的基类。

**关键方法**:
- `GetAttribute()` - 获取属性值
- `SetAttribute()` - 设置属性值
- `FirstMember()` / `NextMember()` - 遍历子元素
- `Owner()` - 获取父元素
- `Name` - 元素名称
- `Type` - 元素类型

**典型用法**:
```csharp
// 获取当前元素
DbElement element = Db.CurrentSession.CurrentElement;

// 读取属性
string name = element.GetAttribute(DbAttributeInstance.Name).ToString();
double position = element.GetAttribute(DbAttributeInstance.Position);

// 设置属性
element.SetAttribute(DbAttributeInstance.Description, "新描述");

// 遍历子元素
DbElement child = element.FirstMember();
while (child.IsValid)
{
    Console.WriteLine(child.Name);
    child = element.NextMember(child);
}

// 获取父元素
DbElement parent = element.Owner();
```

---

### 3. DbAttribute - 属性定义类

**文件**: `Aveva.Pdms.Database.DbAttribute.html`

**用途**: 表示属性的定义(元数据),用于获取属性类型、大小等信息。

**关键属性**:
- `Name` - 属性名称
- `Type` - 属性类型(字符串、整数、实数等)
- `Size` - 属性大小

**典型用法**:
```csharp
// 通过属性实例获取定义
DbAttribute attr = DbAttributeInstance.Name;
Console.WriteLine($"属性名: {attr.Name}");
Console.WriteLine($"类型: {attr.Type}");
```

---

### 4. DbAttributeInstance - 预定义属性实例

**文件**: `Aveva.Pdms.Database.DbAttributeInstance.html`

**用途**: 包含所有系统预定义属性的实例,是访问属性的主要方式。

**常用属性**:
- `Name` - 元素名称
- `Type` - 元素类型
- `Position` - 位置
- `Orientation` - 方向
- `Description` - 描述
- `Owner` - 所有者

**典型用法**:
```csharp
// 使用预定义属性
DbElement element = Db.CurrentSession.CurrentElement;

// 读取名称
string name = element.GetAttribute(DbAttributeInstance.Name).ToString();

// 读取位置
Position pos = (Position)element.GetAttribute(DbAttributeInstance.Position);

// 设置描述
element.SetAttribute(DbAttributeInstance.Description, "测试元素");
```

---

### 5. DatabaseService - 数据库服务类

**文件**: `Aveva.Pdms.Database.DatabaseService.html`

**用途**: 提供项目打开、关闭等高级数据库服务。

**关键方法**:
- `OpenProject()` - 打开项目
- 事件: `MDBOpened`, `MDBClosed`, `Changes`

**典型用法**:
```csharp
DatabaseService dbService = new DatabaseService();

// 订阅事件
dbService.MDBOpened += (sender, e) =>
{
    Console.WriteLine("数据库已打开");
};

// 打开项目
dbService.OpenProject(projectPath);
```

---

## 常见操作示例

### 1. 查询当前选中元素

```csharp
using Aveva.Pdms.Database;

public void QueryCurrentElement()
{
    Db db = Db.CurrentSession;
    if (db == null || !db.IsValid)
    {
        MessageBox.Show("数据库未打开");
        return;
    }

    DbElement ce = db.CurrentElement;
    if (!ce.IsValid)
    {
        MessageBox.Show("未选中任何元素");
        return;
    }

    // 显示元素信息
    string info = $"名称: {ce.Name}\n";
    info += $"类型: {ce.Type}\n";
    info += $"所有者: {ce.Owner().Name}";

    MessageBox.Show(info);
}
```

---

### 2. 遍历元素树

```csharp
public void TraverseElementTree(DbElement root, int depth = 0)
{
    if (!root.IsValid) return;

    // 打印当前元素
    string indent = new string(' ', depth * 2);
    Console.WriteLine($"{indent}{root.Name} ({root.Type})");

    // 递归遍历子元素
    DbElement child = root.FirstMember();
    while (child.IsValid)
    {
        TraverseElementTree(child, depth + 1);
        child = root.NextMember(child);
    }
}

// 使用: 从当前元素开始遍历
DbElement ce = Db.CurrentSession.CurrentElement;
TraverseElementTree(ce);
```

---

### 3. 按类型筛选元素

```csharp
public List<DbElement> FindElementsByType(DbElement root, string elementType)
{
    List<DbElement> results = new List<DbElement>();

    if (!root.IsValid) return results;

    // 检查当前元素
    if (root.Type.ToString() == elementType)
    {
        results.Add(root);
    }

    // 递归搜索子元素
    DbElement child = root.FirstMember();
    while (child.IsValid)
    {
        results.AddRange(FindElementsByType(child, elementType));
        child = root.NextMember(child);
    }

    return results;
}

// 使用: 查找所有管道
List<DbElement> pipes = FindElementsByType(ce, "PIPE");
```

---

### 4. 读取和修改属性

```csharp
public void ModifyElementAttributes(DbElement element)
{
    if (!element.IsValid) return;

    // 读取属性
    string name = element.GetAttribute(DbAttributeInstance.Name).ToString();
    string desc = element.GetAttribute(DbAttributeInstance.Description).ToString();
    Position pos = (Position)element.GetAttribute(DbAttributeInstance.Position);

    Console.WriteLine($"名称: {name}");
    Console.WriteLine($"描述: {desc}");
    Console.WriteLine($"位置: {pos.Easting}, {pos.Northing}, {pos.Elevation}");

    // 修改属性(需要写权限)
    element.SetAttribute(DbAttributeInstance.Description, "更新后的描述");

    // 保存更改
    Db.CurrentSession.SaveWork();
}
```

---

### 5. 创建新元素

```csharp
public DbElement CreateNewElement(DbElement owner, string elementType, string name)
{
    if (!owner.IsValid) return DbElement.Invalid;

    // 创建新元素
    DbElement newElement = owner.AddNew(elementType);

    if (newElement.IsValid)
    {
        // 设置名称
        newElement.SetAttribute(DbAttributeInstance.Name, name);

        // 设置其他属性
        newElement.SetAttribute(DbAttributeInstance.Description, "新创建的元素");

        // 保存
        Db.CurrentSession.SaveWork();
    }

    return newElement;
}

// 使用: 在当前元素下创建新管道
DbElement ce = Db.CurrentSession.CurrentElement;
DbElement newPipe = CreateNewElement(ce, "PIPE", "NEW-PIPE-001");
```

---

## 属性类型对照表

| 属性类型 | C# 类型 | 示例 |
|---------|--------|------|
| STRING | `string` | 名称、描述 |
| INTEGER | `int` | 编号、计数 |
| REAL | `double` | 长度、直径 |
| POSITION | `Position` | 三维坐标 |
| ORIENTATION | `Orientation` | 方向向量 |
| REFERENCE | `DbElement` | 引用其他元素 |
| BOOLEAN | `bool` | 开关标志 |

---

## 最佳实践

### ✅ 推荐做法

1. **始终检查元素有效性**
   ```csharp
   if (element.IsValid)
   {
       // 安全使用元素
   }
   ```

2. **使用预定义属性实例**
   ```csharp
   // 好
   element.GetAttribute(DbAttributeInstance.Name)

   // 避免
   element.GetAttribute("NAME")  // 硬编码字符串
   ```

3. **批量操作时启用事务**
   ```csharp
   try
   {
       // 执行多个修改
       Db.CurrentSession.SaveWork();
   }
   catch (Exception ex)
   {
       // 处理错误
       Db.CurrentSession.Undo();
   }
   ```

4. **遍历大集合时使用迭代器**
   ```csharp
   // 避免一次性加载所有元素到内存
   DbElement child = root.FirstMember();
   while (child.IsValid)
   {
       // 处理当前元素
       child = root.NextMember(child);
   }
   ```

### ❌ 避免的做法

1. **不要假设属性存在**
   ```csharp
   // 先检查属性是否可用
   if (element.HasAttribute(DbAttributeInstance.SomeAttr))
   {
       var value = element.GetAttribute(DbAttributeInstance.SomeAttr);
   }
   ```

2. **不要在循环中频繁调用 SaveWork**
   ```csharp
   // 坏: 每次循环都保存
   foreach (var elem in elements)
   {
       elem.SetAttribute(...);
       Db.CurrentSession.SaveWork();  // 性能差
   }

   // 好: 批量保存
   foreach (var elem in elements)
   {
       elem.SetAttribute(...);
   }
   Db.CurrentSession.SaveWork();  // 一次性保存
   ```

3. **不要忽略异常处理**
   ```csharp
   try
   {
       // 数据库操作
   }
   catch (DbException ex)
   {
       // 记录日志并提示用户
       Log.Error(ex.Message);
       MessageBox.Show("数据库操作失败: " + ex.Message);
   }
   ```

---

## 常见问题排查

### 问题 1: 获取的属性值为 null

**原因**: 属性未设置或不适用于该元素类型

**解决**:
```csharp
object value = element.GetAttribute(attr);
if (value != null && value != DBNull.Value)
{
    // 使用值
}
else
{
    // 使用默认值
}
```

---

### 问题 2: 无法修改属性

**原因**: 没有写权限或元素被锁定

**解决**:
1. 检查是否有 Claim(锁)
2. 确认元素未被其他用户编辑
3. 尝试获取锁后再修改

---

### 问题 3: 遍历速度慢

**原因**: 递归遍历大量元素

**优化**:
1. 使用过滤器缩小范围
2. 考虑使用后台线程
3. 添加进度提示

---

## 参考文档

使用 `aveva-apidoc-index` Skill 查阅:
- `Aveva.Pdms.Database.Db.html` - Db 类详情
- `Aveva.Pdms.Database.DbElement.html` - DbElement 类详情
- `Aveva.Pdms.Database.DbAttributeInstance.html` - 预定义属性列表

## 相关 Skills

- `aveva-apidoc-index`: API 文档检索
- `aveva-pdms-design`: 设计模块(基于 Database)
- `aveva-pdms-piping`: 管道专业(基于 Database)
- `aveva-appframework-core`: UI 集成
