---
name: aveva-pdms-piping
description: AVEVA PDMS/E3D 管道专业开发指南。提供管道、管件、支吊架操作以及管道 fabrication(下料、弯管、焊接)的详细说明和代码示例。Use when: (1) 操作管道元素(Pipe, Branch), (2) 管理管件(Fitment)、阀门(Valve), (3) 生成管段(Pipe Spool), (4) 执行弯管和焊接分析, (5) 查询管道属性(直径、壁厚、材质), (6) 开发管道相关的插件功能。
version: 1.0.0
depends_on:
  - aveva-apidoc-index
  - aveva-pdms-database
---

# AVEVA PDMS Piping 模块开发指南

## 概述

`Aveva.Pdms.Piping` 命名空间提供了 PDMS 管道专业的 API,包括管道元素操作和 Fabrication(加工制造)功能。该模块建立在 Database 模块之上,专注于管道设计的特定需求。

**文档位置**: `chm_extract_piping/`
**主命名空间文件**: `Aveva.Pdms.Piping.html` (如果存在) 或查看 Fabrication 子命名空间

## 核心类索引

### 1. Fabrication 子命名空间

管道模块主要包含 Fabrication(加工制造)相关的类:

#### PipePieceManager - 管段管理器

**文件**: `Aveva.Pdms.Piping.Fabrication.PipePieceManager.html`

**用途**: 管理管道分段(Pipe Piece),用于下料和加工。

**关键方法**:
- `GeneratePipePieces()` - 生成管段
- `GetPipePieces()` - 获取管段列表
- `RemovePipePieces()` - 移除管段
- `GetLastError()` - 获取最后错误信息

**典型用法**:
```csharp
using Aveva.Pdms.Piping.Fabrication;

// 获取管段管理器
PipePieceManager ppm = new PipePieceManager();

// 为指定管道生成管段
DbElement pipe = GetCurrentPipe();
ppm.GeneratePipePieces(pipe);

// 获取生成的管段
List<DbElement> pieces = ppm.GetPipePieces(pipe);

foreach (DbElement piece in pieces)
{
    Console.WriteLine($"管段: {piece.Name}");
}
```

---

#### PipeSpoolManager - 管段组件管理器

**文件**: `Aveva.Pdms.Piping.Fabrication.PipeSpoolManager.html`

**用途**: 管理管段组件(Pipe Spool),用于预制和安装。

**关键方法**:
- `GeneratePipeSpoolsForPipe()` - 为管道生成管段组件
- `GetPipeSpoolForElement()` - 获取元素所属的管段组件
- `GetPipePiecesForSpool()` - 获取管段组件包含的管段
- `RemovePipeSpools()` - 移除管段组件

**典型用法**:
```csharp
// 获取管段组件管理器
PipeSpoolManager psm = new PipeSpoolManager();

// 为管道生成管段组件
DbElement pipe = GetCurrentPipe();
psm.GeneratePipeSpoolsForPipe(pipe);

// 获取管段组件
DbElement spool = psm.GetPipeSpoolForElement(someElement);

if (spool.IsValid)
{
    Console.WriteLine($"管段组件: {spool.Name}");

    // 获取该组件包含的所有管段
    List<DbElement> pieces = psm.GetPipePiecesForSpool(spool);
    Console.WriteLine($"包含 {pieces.Count} 个管段");
}
```

---

#### FabricationMachineManager - 加工设备管理器

**文件**: `Aveva.Pdms.Piping.Fabrication.FabricationMachineManager.html`

**用途**: 管理弯管机和焊机等加工设备,进行可制造性分析。

**关键方法**:
- `SetBendingMachine()` - 设置弯管机
- `SetWeldingMachine()` - 设置焊机
- `CanFabricatePipePiece()` - 检查管段是否可加工
- `BendingMachineAcceptsPipePiece()` - 检查弯管机是否接受该管段
- `WeldingMachineAcceptsPipePiece()` - 检查焊机是否接受该管段
- `GetBendingMachineResult()` - 获取弯管分析结果
- `GetWeldingMachineResult()` - 获取焊接分析结果

**典型用法**:
```csharp
// 获取加工设备管理器
FabricationMachineManager fmm = new FabricationMachineManager();

// 设置弯管机
fmm.SetBendingMachine(bendingMachineElement);

// 检查管段是否可弯曲
DbElement pipePiece = GetPipePiece();
bool canBend = fmm.BendingMachineAcceptsPipePiece(pipePiece);

if (canBend)
{
    Console.WriteLine("该管段可以弯曲");

    // 获取详细分析结果
    BendingMachineResult result = fmm.GetBendingMachineResult(pipePiece);

    if (result.Pass)
    {
        Console.WriteLine($"切割长度: {result.CutLength}");
        Console.WriteLine($"成品长度: {result.FinishedLength}");
        Console.WriteLine($"有效弯曲半径: {result.ValidBendRadius}");
    }
    else
    {
        Console.WriteLine("弯管失败:");
        if (!result.ValidOD)
            Console.WriteLine("  - 管径超出范围");
        if (!result.ValidWallThickness)
            Console.WriteLine("  - 壁厚超出范围");
        if (!result.ValidMaterial)
            Console.WriteLine("  - 材质不支持");
    }
}
```

---

#### BendingMachineResult - 弯管分析结果

**文件**: `Aveva.Pdms.Piping.Fabrication.BendingMachineResult.html`

**用途**: 存储弯管分析的详细结果。

**关键属性**:
- `Pass` - 是否通过检查
- `CutLength` - 切割长度
- `FinishedLength` - 成品长度
- `ValidBendRadius` - 弯曲半径是否有效
- `ValidOD` - 管径是否有效
- `ValidWallThickness` - 壁厚是否有效
- `ValidMaterial` - 材质是否有效
- `ModificationsRequired` - 是否需要修改

**典型用法**:
```csharp
BendingMachineResult result = fmm.GetBendingMachineResult(pipePiece);

if (result.Pass)
{
    // 显示加工参数
    DisplayBendingParameters(result);
}
else
{
    // 显示失败原因
    if (!result.ValidOD)
        MessageBox.Show("管径超出弯管机能力范围");

    if (!result.ValidBendRadius)
        MessageBox.Show("弯曲半径过小");

    if (result.ModificationsRequired)
        MessageBox.Show("需要修改后才能加工");
}
```

---

#### WeldingMachineResult - 焊接分析结果

**文件**: `Aveva.Pdms.Piping.Fabrication.WeldingMachineResult.html`

**用途**: 存储焊接分析的详细结果。

**关键属性**:
- `Pass` - 是否通过检查
- `ValidOD` - 管径是否有效
- `ValidMaterial` - 材质是否有效
- `ValidMaximumLength` - 最大长度是否有效
- `ValidMinimumLength` - 最小长度是否有效
- `MaxWeldedFlanges` - 最大焊接法兰数

---

## 管道元素层次结构

PDMS 管道模块遵循以下层次结构:

```
World
└── Site
    └── Zone
        └── Pipe (管道)
            └── Branch (分支)
                ├── Run (管段)
                ├── Fitment (管件: 弯头、三通、异径管等)
                ├── Valve (阀门)
                └── Flange (法兰)
```

### 常用管道元素类型

| 类型代码 | 说明 | 父类型 |
|---------|------|-------|
| PIPE | 管道 | ZONE |
| BRAN | 分支 | PIPE |
| ELBO | 弯头 | BRAN |
| TEE | 三通 | BRAN |
| REDU | 异径管 | BRAN |
| FLAN | 法兰 | BRAN |
| VALV | 阀门 | BRAN |
| NOZZ | 管嘴 | EQUI |
| CAP | 管帽 | BRAN |

---

## 常见操作示例

### 1. 创建管道

```csharp
using Aveva.Pdms.Database;

public DbElement CreatePipe(DbElement zone, string pipeName)
{
    if (!zone.IsValid || zone.Type.ToString() != "ZONE")
    {
        throw new ArgumentException("必须在 ZONE 下创建管道");
    }

    // 创建管道
    DbElement pipe = zone.AddNew("PIPE");

    if (pipe.IsValid)
    {
        pipe.SetAttribute(DbAttributeInstance.Name, pipeName);
        pipe.SetAttribute(DbAttributeInstance.Description, "新建管道");

        // 设置管道规格
        pipe.SetAttribute(DbAttributeInstance.Specification, "CS150");

        Db.CurrentSession.SaveWork();
    }

    return pipe;
}

// 使用
DbElement zone = Db.CurrentSession.CurrentElement;
DbElement pipe = CreatePipe(zone, "100-P-001");
```

---

### 2. 在管道下创建分支

```csharp
public DbElement CreateBranch(DbElement pipe, string branchName)
{
    if (!pipe.IsValid || pipe.Type.ToString() != "PIPE")
    {
        throw new ArgumentException("必须在 PIPE 下创建分支");
    }

    // 创建分支
    DbElement branch = pipe.AddNew("BRAN");

    if (branch.IsValid)
    {
        branch.SetAttribute(DbAttributeInstance.Name, branchName);

        // 设置分支规格
        branch.SetAttribute(DbAttributeInstance.Specification, "CS150");

        // 设置绝缘类型(如果需要)
        // branch.SetAttribute(DbAttributeInstance.InsulationType, "INSUL");

        Db.CurrentSession.SaveWork();
    }

    return branch;
}

// 使用
DbElement branch = CreateBranch(pipe, "A1");
```

---

### 3. 添加管件(弯头)

```csharp
public DbElement AddElbow(DbElement branch, Position position, double radius)
{
    if (!branch.IsValid || branch.Type.ToString() != "BRAN")
    {
        throw new ArgumentException("必须在 BRAN 下添加管件");
    }

    // 创建弯头
    DbElement elbow = branch.AddNew("ELBO");

    if (elbow.IsValid)
    {
        elbow.SetAttribute(DbAttributeInstance.Name, "ELBOW-001");

        // 设置位置
        elbow.SetAttribute(DbAttributeInstance.Position, position);

        // 设置弯曲半径
        elbow.SetAttribute(DbAttributeInstance.BendRadius, radius);

        Db.CurrentSession.SaveWork();
    }

    return elbow;
}

// 使用
Position pos = new Position(1000, 2000, 3000);
DbElement elbow = AddElbow(branch, pos, 1.5);  // 1.5D 弯头
```

---

### 4. 添加阀门

```csharp
public DbElement AddValve(DbElement branch, Position position, string valveType)
{
    if (!branch.IsValid)
    {
        throw new ArgumentException("分支无效");
    }

    // 创建阀门
    DbElement valve = branch.AddNew("VALV");

    if (valve.IsValid)
    {
        valve.SetAttribute(DbAttributeInstance.Name, "VALVE-001");
        valve.SetAttribute(DbAttributeInstance.Position, position);

        // 设置阀门类型
        // GATE - 闸阀
        // GLOBE - 截止阀
        // CHECK - 止回阀
        // BALL - 球阀
        // BUTTERFLY - 蝶阀
        valve.SetAttribute(DbAttributeInstance.ValveType, valveType);

        Db.CurrentSession.SaveWork();
    }

    return valve;
}

// 使用: 添加闸阀
DbElement gateValve = AddValve(branch, pos, "GATE");
```

---

### 5. 添加法兰

```csharp
public DbElement AddFlange(DbElement branch, Position position)
{
    if (!branch.IsValid)
    {
        throw new ArgumentException("分支无效");
    }

    // 创建法兰
    DbElement flange = branch.AddNew("FLAN");

    if (flange.IsValid)
    {
        flange.SetAttribute(DbAttributeInstance.Name, "FLANGE-001");
        flange.SetAttribute(DbAttributeInstance.Position, position);

        // 设置法兰类型
        // WELDNECK - 对焊法兰
        // SLIPON - 平焊法兰
        // BLIND - 盲板
        flange.SetAttribute(DbAttributeInstance.FlangeType, "WELDNECK");

        Db.CurrentSession.SaveWork();
    }

    return flange;
}

// 使用
DbElement flange = AddFlange(branch, pos);
```

---

### 6. 查询管道属性

```csharp
public void QueryPipeProperties(DbElement pipe)
{
    if (!pipe.IsValid || pipe.Type.ToString() != "PIPE")
    {
        MessageBox.Show("请选择管道元素");
        return;
    }

    string info = $"管道名称: {pipe.Name}\n";

    // 获取规格
    if (pipe.HasAttribute(DbAttributeInstance.Specification))
    {
        string spec = pipe.GetAttribute(DbAttributeInstance.Specification).ToString();
        info += $"规格: {spec}\n";
    }

    // 获取绝缘类型
    if (pipe.HasAttribute(DbAttributeInstance.InsulationType))
    {
        string insul = pipe.GetAttribute(DbAttributeInstance.InsulationType).ToString();
        info += $"绝缘: {insul}\n";
    }

    // 统计分支数量
    int branchCount = 0;
    DbElement child = pipe.FirstMember();
    while (child.IsValid)
    {
        if (child.Type.ToString() == "BRAN")
        {
            branchCount++;
        }
        child = pipe.NextMember(child);
    }
    info += $"分支数量: {branchCount}";

    MessageBox.Show(info);
}

// 使用
DbElement pipe = GetCurrentPipe();
QueryPipeProperties(pipe);
```

---

### 7. 遍历分支下的所有管件

```csharp
public List<DbElement> GetAllFitments(DbElement branch)
{
    List<DbElement> fitments = new List<DbElement>();

    if (!branch.IsValid || branch.Type.ToString() != "BRAN")
    {
        return fitments;
    }

    // 定义管件类型
    HashSet<string> fitmentTypes = new HashSet<string>
    {
        "ELBO",   // 弯头
        "TEE",    // 三通
        "REDU",   // 异径管
        "CAP",    // 管帽
        "FLAN",   // 法兰
        "VALV"    // 阀门
    };

    // 遍历分支下的所有元素
    DbElement child = branch.FirstMember();
    while (child.IsValid)
    {
        if (fitmentTypes.Contains(child.Type.ToString()))
        {
            fitments.Add(child);
        }
        child = branch.NextMember(child);
    }

    return fitments;
}

// 使用
List<DbElement> fitments = GetAllFitments(branch);
Console.WriteLine($"分支下有 {fitments.Count} 个管件");

foreach (DbElement fit in fitments)
{
    Console.WriteLine($"  - {fit.Name} ({fit.Type})");
}
```

---

### 8. 计算管道总长度

```csharp
public double CalculatePipeLength(DbElement branch)
{
    double totalLength = 0;

    if (!branch.IsValid || branch.Type.ToString() != "BRAN")
    {
        return 0;
    }

    // 遍历所有管段(Run)
    DbElement child = branch.FirstMember();
    while (child.IsValid)
    {
        if (child.Type.ToString() == "RUN")
        {
            // 获取管段长度
            if (child.HasAttribute(DbAttributeInstance.Length))
            {
                double length = Convert.ToDouble(
                    child.GetAttribute(DbAttributeInstance.Length));
                totalLength += length;
            }
        }
        child = branch.NextMember(child);
    }

    return totalLength;
}

// 使用
double length = CalculatePipeLength(branch);
Console.WriteLine($"管道总长度: {length:F2} mm");
```

---

### 9. 生成管段组件(Spool)

```csharp
using Aveva.Pdms.Piping.Fabrication;

public void GenerateSpools(DbElement pipe)
{
    if (!pipe.IsValid || pipe.Type.ToString() != "PIPE")
    {
        MessageBox.Show("请选择管道");
        return;
    }

    try
    {
        // 获取管段组件管理器
        PipeSpoolManager psm = new PipeSpoolManager();

        // 生成管段组件
        psm.GeneratePipeSpoolsForPipe(pipe);

        MessageBox.Show("管段组件生成成功");

        // 验证生成结果
        DbElement firstChild = pipe.FirstMember();
        while (firstChild.IsValid)
        {
            if (firstChild.Type.ToString() == "SPOOL")
            {
                Console.WriteLine($"生成管段组件: {firstChild.Name}");
            }
            firstChild = pipe.NextMember(firstChild);
        }
    }
    catch (Exception ex)
    {
        MessageBox.Show($"生成失败: {ex.Message}");
    }
}

// 使用
DbElement pipe = GetCurrentPipe();
GenerateSpools(pipe);
```

---

### 10. 弯管可制造性分析

```csharp
using Aveva.Pdms.Piping.Fabrication;

public void AnalyzeBendability(DbElement pipePiece)
{
    if (!pipePiece.IsValid)
    {
        MessageBox.Show("请选择管段");
        return;
    }

    try
    {
        // 获取加工设备管理器
        FabricationMachineManager fmm = new FabricationMachineManager();

        // 设置弯管机(需要先有弯管机元素)
        DbElement bendingMachine = GetBendingMachine();
        if (bendingMachine.IsValid)
        {
            fmm.SetBendingMachine(bendingMachine);
        }

        // 检查是否可弯曲
        bool canBend = fmm.BendingMachineAcceptsPipePiece(pipePiece);

        if (canBend)
        {
            // 获取详细结果
            BendingMachineResult result = fmm.GetBendingMachineResult(pipePiece);

            string info = $"弯管分析结果:\n\n";
            info += $"通过: {(result.Pass ? "是" : "否")}\n";
            info += $"切割长度: {result.CutLength:F2} mm\n";
            info += $"成品长度: {result.FinishedLength:F2} mm\n";
            info += $"有效弯曲半径: {(result.ValidBendRadius ? "是" : "否")}\n";
            info += $"有效管径: {(result.ValidOD ? "是" : "否")}\n";
            info += $"有效壁厚: {(result.ValidWallThickness ? "是" : "否")}\n";
            info += $"有效材质: {(result.ValidMaterial ? "是" : "否")}";

            MessageBox.Show(info);
        }
        else
        {
            MessageBox.Show("该管段无法用当前弯管机加工");
        }
    }
    catch (Exception ex)
    {
        MessageBox.Show($"分析失败: {ex.Message}");
    }
}

// 使用
DbElement pipePiece = GetSelectedPipePiece();
AnalyzeBendability(pipePiece);
```

---

## 最佳实践

### ✅ 推荐做法

1. **始终验证元素类型**
   ```csharp
   if (element.Type.ToString() == "PIPE")
   {
       // 安全地按管道处理
   }
   ```

2. **使用 Specification 确保一致性**
   ```csharp
   // 创建管道时设置规格
   pipe.SetAttribute(DbAttributeInstance.Specification, "CS150");

   // 分支继承管道规格
   branch.SetAttribute(DbAttributeInstance.Specification, pipe.GetAttribute(DbAttributeInstance.Specification));
   ```

3. **批量操作时使用事务**
   ```csharp
   try
   {
       // 创建多个管件
       Db.CurrentSession.SaveWork();
   }
   catch
   {
       Db.CurrentSession.Undo();
       throw;
   }
   ```

4. **为用户提供清晰的反馈**
   ```csharp
   int count = fitments.Count;
   MessageBox.Show($"找到 {count} 个管件");
   ```

### ❌ 避免的做法

1. **不要假设分支下一定有元素**
   ```csharp
   DbElement first = branch.FirstMember();
   if (first.IsValid)
   {
       // 安全使用
   }
   ```

2. **不要在循环中频繁保存**
   ```csharp
   // 坏
   foreach (var fit in fitments)
   {
       ModifyFitment(fit);
       Db.CurrentSession.SaveWork();  // 慢
   }

   // 好
   foreach (var fit in fitments)
   {
       ModifyFitment(fit);
   }
   Db.CurrentSession.SaveWork();
   ```

3. **不要忘记检查 Fabrication 结果**
   ```csharp
   BendingMachineResult result = fmm.GetBendingMachineResult(piece);

   // 检查所有相关属性
   if (!result.ValidOD || !result.ValidWallThickness || !result.ValidMaterial)
   {
       // 处理失败情况
   }
   ```

---

## 常见问题排查

### 问题 1: 创建的管件位置不正确

**原因**: 坐标系或参考点设置错误

**解决**:
1. 确认使用的是绝对坐标还是相对坐标
2. 检查分支的方向(Orientation)
3. 使用 PDMS 视图验证位置

---

### 问题 2: 管段组件生成失败

**原因**: 管道不完整或有冲突

**解决**:
1. 检查管道是否有开放的端点
2. 确认所有管件都已正确连接
3. 查看错误日志: `psm.GetLastError()`

---

### 问题 3: 弯管分析总是失败

**原因**: 弯管机参数限制

**解决**:
1. 检查弯管机的能力范围(管径、壁厚、弯曲半径)
2. 确认管段材质是否在支持列表中
3. 调整弯管机设置或修改管段参数

---

## 参考文档

使用 `aveva-apidoc-index` Skill 查阅:
- `Aveva.Pdms.Piping.Fabrication.PipePieceManager.html` - 管段管理器
- `Aveva.Pdms.Piping.Fabrication.PipeSpoolManager.html` - 管段组件管理器
- `Aveva.Pdms.Piping.Fabrication.FabricationMachineManager.html` - 加工设备管理器
- `Aveva.Pdms.Piping.Fabrication.BendingMachineResult.html` - 弯管分析结果

## 相关 Skills

- `aveva-apidoc-index`: API 文档检索
- `aveva-pdms-database`: 数据库基础操作
- `aveva-pdms-design`: 设计模块
- `aveva-pdms-geometry`: 几何计算(管道定位)
- `aveva-appframework-core`: UI 集成
