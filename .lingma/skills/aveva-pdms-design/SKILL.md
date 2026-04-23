---
name: aveva-pdms-design
description: AVEVA PDMS/E3D 设计模块开发指南。提供设备建模、结构设计、元件操作等设计专业功能的详细说明和代码示例。Use when: (1) 创建设备或结构模型, (2) 操作设计元件(Equipment, Structure), (3) 管理设计层次结构, (4) 执行设计相关的辅助功能, (5) 清除生产标签, (6) 开发设计模块相关的插件。
version: 1.0.0
depends_on:
  - aveva-apidoc-index
  - aveva-pdms-database
---

# AVEVA PDMS Design 模块开发指南

## 概述

`Aveva.Pdms.Design` 命名空间提供了 PDMS 设计模块的 API,主要用于设备建模、结构设计和相关辅助功能。该模块建立在 Database 模块之上,专注于设计专业的特定需求。

**文档位置**: `chm_extract_design/`
**主命名空间文件**: `Aveva.Pdms.Design.html`

## 核心类索引

### 1. Aid - PML Aid 接口类

**文件**: `Aveva.Pdms.Design.Aid.html`

**用途**: 提供与 PML(PDMS Macro Language) Aid 功能的接口,用于执行设计辅助操作。

**关键方法**:
- `ClearPipeProductionTags()` - 清除管道生产标签
- `UnenhanceAll()` - 取消所有增强显示

**典型用法**:
```csharp
using Aveva.Pdms.Design;

// 清除管道生产标签
Aid.ClearPipeProductionTags();

// 取消所有增强显示
Aid.UnenhanceAll();
```

**注意事项**:
- 该模块相对简单,主要功能是桥接 PML 宏命令
- 大部分设计操作通过 Database 模块的 DbElement 完成

---

## 设计模块架构说明

### 设计元素层次结构

PDMS 设计模块遵循以下层次结构:

```
World (世界)
└── Site (站点)
    └── Zone (区域)
        ├── Equipment (设备)
        │   ├── Component (组件)
        │   └── Primitive (图元)
        └── Structure (结构)
            ├── Member (构件)
            └── Panel (板)
```

### 元素类型常量

常用的设计元素类型:

| 类型代码 | 说明 | 父类型 |
|---------|------|-------|
| SITE | 站点 | WORLD |
| ZONE | 区域 | SITE |
| EQUI | 设备 | ZONE |
| COMP | 组件 | EQUI |
| PRIM | 图元 | COMP |
| STRU | 结构 | ZONE |
| MEMB | 构件 | STRU |
| PANE | 板 | STRU |

---

## 常见操作示例

### 1. 创建设备

```csharp
using Aveva.Pdms.Database;
using Aveva.Pdms.Design;

public DbElement CreateEquipment(DbElement zone, string equipName)
{
    if (!zone.IsValid || zone.Type.ToString() != "ZONE")
    {
        throw new ArgumentException("必须在 ZONE 下创建设备");
    }

    // 创建设备
    DbElement equipment = zone.AddNew("EQUI");

    if (equipment.IsValid)
    {
        // 设置设备属性
        equipment.SetAttribute(DbAttributeInstance.Name, equipName);
        equipment.SetAttribute(DbAttributeInstance.Description, "新建设备");

        // 设置位置(如果需要)
        Position pos = new Position(0, 0, 0);
        equipment.SetAttribute(DbAttributeInstance.Position, pos);

        // 保存
        Db.CurrentSession.SaveWork();
    }

    return equipment;
}

// 使用
DbElement zone = Db.CurrentSession.CurrentElement;
DbElement equip = CreateEquipment(zone, "PUMP-001");
```

---

### 2. 在设备下添加组件

```csharp
public DbElement AddComponent(DbElement equipment, string compType, string compName)
{
    if (!equipment.IsValid || equipment.Type.ToString() != "EQUI")
    {
        throw new ArgumentException("必须在 EQUI 下创建组件");
    }

    // 创建组件
    DbElement component = equipment.AddNew(compType);

    if (component.IsValid)
    {
        component.SetAttribute(DbAttributeInstance.Name, compName);

        // 常见组件类型: NOZZ(管嘴), OBST(障碍物), etc.
        Db.CurrentSession.SaveWork();
    }

    return component;
}

// 使用: 添加管嘴
DbElement nozzle = AddComponent(equip, "NOZZ", "NOZZLE-A1");
```

---

### 3. 创建设备图元(几何体)

```csharp
public DbElement AddPrimitive(DbElement component, string primType)
{
    if (!component.IsValid)
    {
        throw new ArgumentException("组件无效");
    }

    // 创建图元
    DbElement primitive = component.AddNew(primType);

    if (primitive.IsValid)
    {
        // 常见图元类型:
        // BOX - 长方体
        // CYLI - 圆柱体
        // SPHE - 球体
        // DISH - 封头
        // CONE - 锥体

        primitive.SetAttribute(DbAttributeInstance.Name, primType + "-001");

        // 设置尺寸(根据图元类型不同)
        if (primType == "BOX")
        {
            // 设置长宽高
            primitive.SetAttribute(DbAttributeInstance.XLength, 1000);
            primitive.SetAttribute(DbAttributeInstance.YLength, 500);
            primitive.SetAttribute(DbAttributeInstance.ZLength, 800);
        }
        else if (primType == "CYLI")
        {
            // 设置直径和高度
            primitive.SetAttribute(DbAttributeInstance.Diameter, 500);
            primitive.SetAttribute(DbAttributeInstance.Height, 1000);
        }

        Db.CurrentSession.SaveWork();
    }

    return primitive;
}

// 使用: 添加圆柱体
DbElement cylinder = AddPrimitive(component, "CYLI");
```

---

### 4. 创建结构

```csharp
public DbElement CreateStructure(DbElement zone, string structName)
{
    if (!zone.IsValid || zone.Type.ToString() != "ZONE")
    {
        throw new ArgumentException("必须在 ZONE 下创建结构");
    }

    // 创建结构
    DbElement structure = zone.AddNew("STRU");

    if (structure.IsValid)
    {
        structure.SetAttribute(DbAttributeInstance.Name, structName);
        structure.SetAttribute(DbAttributeInstance.Description, "新建结构");

        Db.CurrentSession.SaveWork();
    }

    return structure;
}

// 使用
DbElement structure = CreateStructure(zone, "STEEL-STRUCT-01");
```

---

### 5. 添加结构构件

```csharp
public DbElement AddStructuralMember(DbElement structure, string memberType)
{
    if (!structure.IsValid || structure.Type.ToString() != "STRU")
    {
        throw new ArgumentException("必须在 STRU 下创建构件");
    }

    // 创建构件
    DbElement member = structure.AddNew("MEMB");

    if (member.IsValid)
    {
        member.SetAttribute(DbAttributeInstance.Name, "BEAM-001");

        // 设置截面类型
        member.SetAttribute(DbAttributeInstance.SectionType, "I-BEAM");

        // 设置起点和终点
        Position startPos = new Position(0, 0, 0);
        Position endPos = new Position(5000, 0, 3000);

        member.SetAttribute(DbAttributeInstance.StartPosition, startPos);
        member.SetAttribute(DbAttributeInstance.EndPosition, endPos);

        Db.CurrentSession.SaveWork();
    }

    return member;
}

// 使用
DbElement beam = AddStructuralMember(structure, "MEMB");
```

---

### 6. 遍历设计树

```csharp
public void TraverseDesignTree(DbElement root, int depth = 0)
{
    if (!root.IsValid) return;

    string indent = new string(' ', depth * 2);
    string info = $"{indent}{root.Name} [{root.Type}]";

    // 显示额外信息
    if (root.HasAttribute(DbAttributeInstance.Position))
    {
        Position pos = (Position)root.GetAttribute(DbAttributeInstance.Position);
        info += $" @ ({pos.Easting:F0}, {pos.Northing:F0}, {pos.Elevation:F0})";
    }

    Console.WriteLine(info);

    // 递归遍历
    DbElement child = root.FirstMember();
    while (child.IsValid)
    {
        TraverseDesignTree(child, depth + 1);
        child = root.NextMember(child);
    }
}

// 使用: 从站点开始遍历
DbElement site = FindSiteByName("SITE-001");
TraverseDesignTree(site);
```

---

### 7. 查找指定类型的元素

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

    // 递归搜索
    DbElement child = root.FirstMember();
    while (child.IsValid)
    {
        results.AddRange(FindElementsByType(child, elementType));
        child = root.NextMember(child);
    }

    return results;
}

// 使用: 查找所有设备
List<DbElement> equipments = FindElementsByType(site, "EQUI");

// 使用: 查找所有管嘴
List<DbElement> nozzles = FindElementsByType(site, "NOZZ");
```

---

### 8. 复制设备

```csharp
public DbElement DuplicateEquipment(DbElement sourceEquip, DbElement targetZone, string newName)
{
    if (!sourceEquip.IsValid || sourceEquip.Type.ToString() != "EQUI")
    {
        throw new ArgumentException("源元素必须是设备");
    }

    if (!targetZone.IsValid || targetZone.Type.ToString() != "ZONE")
    {
        throw new ArgumentException("目标必须是区域");
    }

    // 在新区域下创建设备
    DbElement newEquip = targetZone.AddNew("EQUI");

    if (newEquip.IsValid)
    {
        newEquip.SetAttribute(DbAttributeInstance.Name, newName);

        // 复制位置
        if (sourceEquip.HasAttribute(DbAttributeInstance.Position))
        {
            Position pos = (Position)sourceEquip.GetAttribute(DbAttributeInstance.Position);
            newEquip.SetAttribute(DbAttributeInstance.Position, pos);
        }

        // 复制方向
        if (sourceEquip.HasAttribute(DbAttributeInstance.Orientation))
        {
            Orientation orient = (Orientation)sourceEquip.GetAttribute(DbAttributeInstance.Orientation);
            newEquip.SetAttribute(DbAttributeInstance.Orientation, orient);
        }

        // 递归复制子元素
        CopyChildren(sourceEquip, newEquip);

        Db.CurrentSession.SaveWork();
    }

    return newEquip;
}

private void CopyChildren(DbElement source, DbElement target)
{
    DbElement child = source.FirstMember();
    while (child.IsValid)
    {
        // 创建相同类型的子元素
        DbElement newChild = target.AddNew(child.Type.ToString());

        if (newChild.IsValid)
        {
            // 复制名称
            newChild.SetAttribute(DbAttributeInstance.Name, child.Name);

            // 复制所有可写属性
            CopyAttributes(child, newChild);

            // 递归复制子元素
            CopyChildren(child, newChild);
        }

        child = source.NextMember(child);
    }
}

private void CopyAttributes(DbElement source, DbElement target)
{
    // 注意: 实际实现需要遍历所有属性并复制
    // 这里简化处理,只复制常用属性

    if (source.HasAttribute(DbAttributeInstance.Description))
    {
        target.SetAttribute(DbAttributeInstance.Description,
            source.GetAttribute(DbAttributeInstance.Description));
    }

    if (source.HasAttribute(DbAttributeInstance.Position))
    {
        target.SetAttribute(DbAttributeInstance.Position,
            source.GetAttribute(DbAttributeInstance.Position));
    }

    // ... 复制其他属性
}
```

---

## 使用 Aid 类

### 清除管道生产标签

```csharp
using Aveva.Pdms.Design;

// 清除所有管道的生产标签
Aid.ClearPipeProductionTags();

MessageBox.Show("生产标签已清除");
```

### 取消增强显示

```csharp
// 取消所有元素的增强显示
Aid.UnenhanceAll();
```

---

## 最佳实践

### ✅ 推荐做法

1. **始终验证元素类型**
   ```csharp
   if (element.Type.ToString() == "EQUI")
   {
       // 安全地按设备处理
   }
   ```

2. **使用事务批量操作**
   ```csharp
   try
   {
       // 执行多个创建/修改操作
       Db.CurrentSession.SaveWork();
   }
   catch (Exception ex)
   {
       Db.CurrentSession.Undo();
       throw;
   }
   ```

3. **为用户提供进度反馈**
   ```csharp
   int total = elements.Count;
   for (int i = 0; i < total; i++)
   {
       // 处理元素
       UpdateProgress(i, total);
   }
   ```

4. **记录操作日志**
   ```csharp
   Log.Info($"创建设备: {equipName} 在区域: {zone.Name}");
   ```

### ❌ 避免的做法

1. **不要硬编码元素类型字符串**
   ```csharp
   // 坏
   if (element.Type.ToString() == "EQUI")

   // 好: 定义常量
   public const string ElementType_Equipment = "EQUI";
   if (element.Type.ToString() == ElementType_Equipment)
   ```

2. **不要在循环中频繁保存**
   ```csharp
   // 坏
   foreach (var elem in elements)
   {
       ModifyElement(elem);
       Db.CurrentSession.SaveWork();  // 慢
   }

   // 好
   foreach (var elem in elements)
   {
       ModifyElement(elem);
   }
   Db.CurrentSession.SaveWork();  // 一次性保存
   ```

3. **不要忽略无效元素**
   ```csharp
   // 始终检查
   if (!element.IsValid)
   {
       Log.Warning("遇到无效元素,跳过");
       continue;
   }
   ```

---

## 常见问题排查

### 问题 1: 创建的元素不可见

**原因**: 可能需要刷新视图或元素位置超出可视范围

**解决**:
1. 检查元素位置是否正确
2. 调用视图刷新
3. 使用"Zoom All"查看整个模型

---

### 问题 2: 无法在某个位置创建元素

**原因**: 父元素类型不正确

**解决**:
```csharp
// 检查父元素类型
if (parent.Type.ToString() != expectedParentType)
{
    throw new InvalidOperationException(
        $"不能在 {parent.Type} 下创建 {elementType}");
}
```

---

### 问题 3: 复制的元素缺少子元素

**原因**: 递归复制逻辑有误

**解决**:
1. 检查 `CopyChildren` 是否正确递归
2. 确认子元素类型是否支持复制
3. 查看日志确认每一步的执行情况

---

## 参考文档

使用 `aveva-apidoc-index` Skill 查阅:
- `Aveva.Pdms.Design.Aid.html` - Aid 类详情
- `Aveva.Pdms.Database.DbElement.html` - 元素操作(基础)

## 相关 Skills

- `aveva-apidoc-index`: API 文档检索
- `aveva-pdms-database`: 数据库基础操作
- `aveva-pdms-piping`: 管道专业(与设计类似)
- `aveva-appframework-core`: UI 集成
