---
name: aveva-pdms-graphics
description: AVEVA PDMS/E3D 图形模块开发指南。提供颜色管理 (Colour)、绘图列表 (DrawList)、图形渲染等功能的详细说明和代码示例。Use when: (1) 需要自定义颜色设置, (2) 创建和管理绘图列表, (3) 控制图形显示和视图更新, (4) 实现自定义图形渲染, (5) 处理透明度和图层, (6) 开发图形相关的插件功能。
version: 1.0.0
depends_on:
  - aveva-apidoc-index
  - aveva-pdms-database
---

# AVEVA PDMS Graphics 模块开发指南

## 概述

`Aveva.Pdms.Graphics` 命名空间提供了 PDMS 的图形渲染功能，主要用于：
- **颜色管理**：定义和操作颜色、颜色表
- **绘图列表**：管理和渲染图形元素集合
- **视图控制**：控制图形显示、刷新
- **图形渲染**：自定义图形绘制

**文档位置**: `chm_extract_graphics/`
**主命名空间**: `Aveva.Pdms.Graphics`
**核心类数量**: 约 23 个

**注意**: Graphics 模块的文档相对较少，很多功能可能通过 Database 模块的元素属性间接实现。

## 核心类索引

### 1. Colour - 颜色类

**文件**: `Aveva.Pdms.Graphics.Colour.html`

**用途**: 表示一个 RGB 颜色值，用于图形渲染和元素显示。

**关键属性**:
- `Red` - 红色分量 (0-255)
- `Green` - 绿色分量 (0-255)
- `Blue` - 蓝色分量 (0-255)
- `Index` - 颜色索引（如果使用预定义颜色）
- `Name` - 颜色名称

**典型用法**:

```csharp
using Aveva.Pdms.Graphics;

// 创建自定义颜色
Colour myColor = new Colour();
myColor.Red = 255;
myColor.Green = 128;
myColor.Blue = 0;  // 橙色

Console.WriteLine($"RGB: ({myColor.Red}, {myColor.Green}, {myColor.Blue})");

// 使用预定义颜色
Colour red = Colour.Red;
Colour green = Colour.Green;
Colour blue = Colour.Blue;

// 获取颜色索引
int colorIndex = myColor.Index;

// 通过索引获取颜色
Colour indexedColor = GetColourByIndex(colorIndex);
```

---

#### 预定义颜色

**文件**: `Aveva.Pdms.Graphics.Colours.html`

**用途**: 提供一组预定义的颜色常量。

**典型用法**:

```csharp
// 访问预定义颜色表
Colours colourTable = Colours.ColourTable;

// 获取标准颜色
Colour standardRed = colourTable.Red;
Colour standardGreen = colourTable.Green;
Colour standardBlue = colourTable.Blue;

// 遍历所有预定义颜色
foreach (Colour color in colourTable.AllColours)
{
    Console.WriteLine($"颜色: {color.Name} - RGB({color.Red}, {color.Green}, {color.Blue})");
}
```

---

### 2. DrawList - 绘图列表类

**文件**: `Aveva.Pdms.Graphics.DrawList.html`

**用途**: 管理一组待绘制的图形元素，用于批量渲染和视图更新。

**关键方法**:
- `Add()` - 添加图形元素到列表（多个重载）
- `AddOnly()` - 仅添加（不立即渲染）
- `AddReferences()` - 添加引用
- `Clear()` - 清空列表
- `Refresh()` - 刷新显示

**典型用法**:

```csharp
using Aveva.Pdms.Graphics;
using Aveva.Pdms.Database;

// 创建绘图列表
DrawList drawList = new DrawList();

// 添加单个元素
DbElement element = GetCurrentElement();
drawList.Add(element);

// 添加多个元素
List<DbElement> elements = GetSelectedElements();
foreach (var elem in elements)
{
    drawList.Add(elem);
}

// 或者使用 AddOnly 批量添加（性能更好）
drawList.AddOnly(elements.ToArray());

// 刷新显示
drawList.Refresh();

// 清空列表
drawList.Clear();
```

---

## 常见开发场景

### 场景 1: 高亮显示选中的元素

```csharp
using Aveva.Pdms.Graphics;
using Aveva.Pdms.Database;

public class ElementHighlighter
{
    private DrawList _highlightList;
    private Colour _highlightColor;
    
    public ElementHighlighter()
    {
        // 创建高亮绘图列表
        _highlightList = new DrawList();
        
        // 设置高亮颜色（黄色）
        _highlightColor = new Colour();
        _highlightColor.Red = 255;
        _highlightColor.Green = 255;
        _highlightColor.Blue = 0;
    }
    
    /// <summary>
    /// 高亮显示指定元素
    /// </summary>
    public void HighlightElement(DbElement element)
    {
        if (element == null || !element.IsValid)
            return;
        
        // 清除之前的高亮
        _highlightList.Clear();
        
        // 添加要高亮的元素
        _highlightList.Add(element);
        
        // 应用高亮颜色
        ApplyColor(element, _highlightColor);
        
        // 刷新显示
        _highlightList.Refresh();
    }
    
    /// <summary>
    /// 清除所有高亮
    /// </summary>
    public void ClearHighlight()
    {
        _highlightList.Clear();
        _highlightList.Refresh();
    }
    
    private void ApplyColor(DbElement element, Colour color)
    {
        // 通过设置元素属性来改变颜色
        // 注意：具体属性名可能因 PDMS 版本而异
        if (element.HasAttribute(DbAttributeInstance.Colour))
        {
            element.SetAttribute(DbAttributeInstance.Colour, color.Index);
        }
    }
}

// 使用
var highlighter = new ElementHighlighter();

// 高亮当前元素
DbElement currentElement = CurrentElement.Element;
highlighter.HighlightElement(currentElement);

// 清除高亮
highlighter.ClearHighlight();
```

---

### 场景 2: 创建自定义颜色方案

```csharp
using Aveva.Pdms.Graphics;

public class CustomColorScheme
{
    private Dictionary<string, Colour> _colors;
    
    public CustomColorScheme()
    {
        _colors = new Dictionary<string, Colour>();
        InitializeDefaultColors();
    }
    
    private void InitializeDefaultColors()
    {
        // 定义管道颜色
        AddColor("Pipe_Steam", 255, 100, 100);   // 红色 - 蒸汽管
        AddColor("Pipe_Water", 100, 100, 255);   // 蓝色 - 水管
        AddColor("Pipe_Gas", 255, 200, 0);       // 黄色 - 气管
        AddColor("Pipe_Oil", 50, 150, 50);       // 绿色 - 油管
        
        // 定义设备颜色
        AddColor("Equipment_Pump", 200, 200, 200); // 灰色 - 泵
        AddColor("Equipment_Tank", 150, 100, 50);  // 棕色 - 罐
        
        // 定义结构颜色
        AddColor("Structure_Beam", 100, 100, 100); // 深灰 - 梁
        AddColor("Structure_Column", 120, 120, 120); // 中灰 - 柱
    }
    
    public void AddColor(string name, int red, int green, int blue)
    {
        var color = new Colour();
        color.Red = red;
        color.Green = green;
        color.Blue = blue;
        
        _colors[name] = color;
    }
    
    public Colour GetColor(string name)
    {
        if (_colors.ContainsKey(name))
        {
            return _colors[name];
        }
        
        // 返回默认颜色（白色）
        return new Colour { Red = 255, Green = 255, Blue = 255 };
    }
    
    public void ApplyColorScheme(DbElement element, string schemeName)
    {
        Colour color = GetColor(schemeName);
        ApplyColorToElement(element, color);
    }
    
    private void ApplyColorToElement(DbElement element, Colour color)
    {
        if (element.IsValid && element.HasAttribute(DbAttributeInstance.Colour))
        {
            element.SetAttribute(DbAttributeInstance.Colour, color.Index);
        }
    }
}

// 使用
var colorScheme = new CustomColorScheme();

// 为管道应用颜色
DbElement pipe = GetPipeElement();
colorScheme.ApplyColorScheme(pipe, "Pipe_Steam");  // 红色

// 为设备应用颜色
DbElement equipment = GetEquipmentElement();
colorScheme.ApplyColorScheme(equipment, "Equipment_Pump");  // 灰色
```

---

### 场景 3: 批量更新元素颜色

```csharp
using Aveva.Pdms.Graphics;
using Aveva.Pdms.Database;

public class BatchColorUpdater
{
    private DrawList _drawList;
    private int _processedCount = 0;
    
    public BatchColorUpdater()
    {
        _drawList = new DrawList();
    }
    
    /// <summary>
    /// 批量更新符合条件的元素颜色
    /// </summary>
    public void UpdateColorsByCondition(List<DbElement> elements, 
                                       Func<DbElement, bool> condition,
                                       Colour newColor)
    {
        _processedCount = 0;
        
        foreach (var element in elements)
        {
            if (!element.IsValid)
                continue;
            
            // 检查是否符合条件
            if (condition(element))
            {
                // 更新颜色
                if (element.HasAttribute(DbAttributeInstance.Colour))
                {
                    element.SetAttribute(DbAttributeInstance.Colour, newColor.Index);
                    _processedCount++;
                    
                    // 添加到绘图列表
                    _drawList.Add(element);
                }
            }
        }
        
        // 批量刷新显示
        if (_processedCount > 0)
        {
            _drawList.Refresh();
            Console.WriteLine($"已更新 {_processedCount} 个元素的颜色");
        }
    }
    
    /// <summary>
    /// 按类型更新颜色
    /// </summary>
    public void UpdateColorsByType(DbElement root, string elementType, Colour color)
    {
        List<DbElement> elements = FindElementsByType(root, elementType);
        UpdateColorsByCondition(elements, e => true, color);
    }
    
    private List<DbElement> FindElementsByType(DbElement root, string elementType)
    {
        var results = new List<DbElement>();
        
        if (!root.IsValid)
            return results;
        
        if (root.Type.ToString() == elementType)
        {
            results.Add(root);
        }
        
        DbElement child = root.FirstMember();
        while (child.IsValid)
        {
            results.AddRange(FindElementsByType(child, elementType));
            child = root.NextMember(child);
        }
        
        return results;
    }
}

// 使用
var updater = new BatchColorUpdater();

// 将所有管道更新为红色
Colour pipeColor = new Colour { Red = 255, Green = 0, Blue = 0 };
updater.UpdateColorsByType(siteElement, "PIPE", pipeColor);

// 将特定条件的元素更新为蓝色
Colour specialColor = new Colour { Red = 0, Green = 0, Blue = 255 };
updater.UpdateColorsByCondition(
    allElements,
    elem => elem.Name.StartsWith("CRITICAL"),
    specialColor
);
```

---

### 场景 4: 视图刷新控制

```csharp
using Aveva.Pdms.Graphics;

public class ViewRefreshManager
{
    private DrawList _refreshList;
    
    public ViewRefreshManager()
    {
        _refreshList = new DrawList();
    }
    
    /// <summary>
    /// 添加需要刷新的元素
    /// </summary>
    public void MarkForRefresh(DbElement element)
    {
        if (element != null && element.IsValid)
        {
            _refreshList.Add(element);
        }
    }
    
    /// <summary>
    /// 批量添加需要刷新的元素
    /// </summary>
    public void MarkForRefresh(List<DbElement> elements)
    {
        foreach (var element in elements)
        {
            MarkForRefresh(element);
        }
    }
    
    /// <summary>
    /// 执行刷新
    /// </summary>
    public void Refresh()
    {
        if (_refreshList.Count > 0)
        {
            _refreshList.Refresh();
            Console.WriteLine($"已刷新 {_refreshList.Count} 个元素的显示");
            
            // 清空列表，准备下次使用
            _refreshList.Clear();
        }
    }
    
    /// <summary>
    /// 强制完全刷新视图
    /// </summary>
    public void FullRefresh()
    {
        _refreshList.Clear();
        _refreshList.Refresh();
    }
}

// 使用
var refreshManager = new ViewRefreshManager();

// 修改多个元素
ModifyElement1();
refreshManager.MarkForRefresh(element1);

ModifyElement2();
refreshManager.MarkForRefresh(element2);

// 一次性刷新
refreshManager.Refresh();
```

---

### 场景 5: 透明度效果（如果支持）

```csharp
using Aveva.Pdms.Graphics;
using Aveva.Pdms.Database;

public class TransparencyManager
{
    /// <summary>
    /// 设置元素透明度
    /// </summary>
    /// <param name="element">目标元素</param>
    /// <param name="alpha">透明度 (0-255, 0=完全透明, 255=完全不透明)</param>
    public void SetTransparency(DbElement element, int alpha)
    {
        if (!element.IsValid)
            return;
        
        // 限制范围
        alpha = Math.Max(0, Math.Min(255, alpha));
        
        try
        {
            // 注意：PDMS 可能不直接支持透明度
            // 这里展示概念，实际实现取决于 PDMS 版本
            
            // 方法 1: 通过颜色索引模拟（使用半透明颜色）
            Colour semiTransparentColor = GetSemiTransparentColor(alpha);
            
            if (element.HasAttribute(DbAttributeInstance.Colour))
            {
                element.SetAttribute(DbAttributeInstance.Colour, semiTransparentColor.Index);
            }
            
            // 方法 2: 通过显示属性控制（如果支持）
            // element.SetAttribute(DbAttributeInstance.Transparency, alpha / 255.0);
        }
        catch (Exception ex)
        {
            Console.WriteLine($"设置透明度失败: {ex.Message}");
        }
    }
    
    private Colour GetSemiTransparentColor(int alpha)
    {
        // 根据透明度选择合适的颜色索引
        // 实际实现需要根据 PDMS 的颜色表
        
        if (alpha < 128)
        {
            // 较透明 - 使用浅色
            return new Colour { Red = 200, Green = 200, Blue = 200 };
        }
        else
        {
            // 较不透明 - 使用正常色
            return new Colour { Red = 100, Green = 100, Blue = 100 };
        }
    }
}

// 使用
var transparencyMgr = new TransparencyManager();

// 设置半透明
DbElement element = GetCurrentElement();
transparencyMgr.SetTransparency(element, 128);  // 50% 透明
```

---

## 最佳实践

### ✅ 推荐做法

1. **使用 DrawList 批量更新**
   ```csharp
   // 好: 批量添加后一次刷新
   DrawList list = new DrawList();
   foreach (var elem in elements)
   {
       list.Add(elem);
   }
   list.Refresh();  // 一次刷新
   
   // 避免: 每次都刷新
   foreach (var elem in elements)
   {
       var singleList = new DrawList();
       singleList.Add(elem);
       singleList.Refresh();  // 慢
   }
   ```

2. **缓存常用颜色**
   ```csharp
   // 好: 缓存颜色对象
   private static readonly Colour RedColor = new Colour { Red = 255, Green = 0, Blue = 0 };
   
   // 避免: 每次都创建
   foreach (var elem in elements)
   {
       var color = new Colour { Red = 255, Green = 0, Blue = 0 };  // 浪费
   }
   ```

3. **检查元素有效性后再操作**
   ```csharp
   if (element.IsValid && element.HasAttribute(DbAttributeInstance.Colour))
   {
       element.SetAttribute(DbAttributeInstance.Colour, color.Index);
   }
   ```

### ❌ 避免的做法

1. **不要频繁创建 DrawList**
   ```csharp
   // 坏
   foreach (var elem in elements)
   {
       var list = new DrawList();  // 重复创建
       list.Add(elem);
       list.Refresh();
   }
   
   // 好
   var list = new DrawList();
   foreach (var elem in elements)
   {
       list.Add(elem);
   }
   list.Refresh();
   ```

2. **不要假设所有元素都有颜色属性**
   ```csharp
   // 坏: 可能抛出异常
   element.SetAttribute(DbAttributeInstance.Colour, color.Index);
   
   // 好: 先检查
   if (element.HasAttribute(DbAttributeInstance.Colour))
   {
       element.SetAttribute(DbAttributeInstance.Colour, color.Index);
   }
   ```

---

## 常见问题排查

### 问题 1: 颜色更改不生效

**原因**: 需要刷新视图或元素不支持该颜色

**解决**:
```csharp
// 确保刷新显示
drawList.Add(element);
drawList.Refresh();

// 或者使用命令行刷新
Command.FormRefresh();
```

---

### 问题 2: DrawList 为空

**原因**: 没有正确添加元素或元素无效

**解决**:
```csharp
if (element.IsValid)
{
    drawList.Add(element);
    Console.WriteLine($"已添加元素: {element.Name}");
}
else
{
    Console.WriteLine("元素无效，无法添加到绘图列表");
}
```

---

## 参考文档

使用 `aveva-apidoc-index` Skill 查阅:
- `Aveva.Pdms.Graphics.Colour.html` - Colour 类详情
- `Aveva.Pdms.Graphics.Colours.html` - 预定义颜色
- `Aveva.Pdms.Graphics.DrawList.html` - DrawList 类详情

## 相关 Skills

- `aveva-apidoc-index`: API 文档检索
- `aveva-pdms-database`: 数据库操作（元素属性）
- `aveva-pdms-utilities`: 实用工具（界面刷新）

---

## 注意事项

⚠️ **Graphics 模块限制**:
- PDMS 的图形功能主要通过 Database 模块的元素属性实现
- 直接的图形渲染 API 可能有限
- 某些高级图形功能可能需要通过 PML 命令间接实现
- 建议结合 `aveva-pdms-utilities` 的 CommandLine 使用
