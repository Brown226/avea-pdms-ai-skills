---
name: aveva-pdms-shared
description: AVEVA PDMS/E3D 共享组件开发指南。提供剪贴板操作 (Clipboard)、当前元素事件 (CurrentElementChanged)、数据列表 (DatalListing) 等跨模块共享功能的详细说明和代码示例。Use when: (1) 需要在插件间传递数据, (2) 监听当前选中元素变化, (3) 使用剪贴板复制/粘贴元素, (4) 处理 Datal 数据列表, (5) 实现模块间通信, (6) 开发需要共享功能的插件。
version: 1.0.0
depends_on:
  - aveva-apidoc-index
  - aveva-pdms-database
---

# AVEVA PDMS Shared 模块开发指南

## 概述

`Aveva.Pdms.Shared` 命名空间提供了 PDMS 中跨模块共享的组件和功能，主要用于：
- **剪贴板操作**：在插件间传递数据、复制/粘贴元素
- **事件通知**：监听当前元素变化、全局事件
- **数据列表**：处理 Datal 格式的数据
- **共享资源**：跨模块访问的公共资源

**文档位置**: `chm_extract_shared/`
**主命名空间**: `Aveva.Pdms.Shared`
**核心类数量**: 约 42 个

## 核心类索引

### 1. Clipboard - 剪贴板类

**文件**: `Aveva.Pdms.Shared.Clipboard.html`

**用途**: 提供 PDMS 剪贴板功能，用于在插件之间传递数据，支持不同的剪贴板模式。

**关键属性**:
- `CurrentClipboard` - 获取当前剪贴板实例
- `Mode` - 剪贴板模式（复制、剪切等）

**关键方法**:
- 通过 `CurrentClipboard` 访问剪贴板内容
- 设置剪贴板数据

**典型用法**:

```csharp
using Aveva.Pdms.Shared;

// 获取当前剪贴板
Clipboard clipboard = Clipboard.CurrentClipboard;

if (clipboard != null)
{
    // 检查剪贴板是否有数据
    if (clipboard.HasData)
    {
        // 读取剪贴板内容
        object data = clipboard.GetData();
        
        // 处理数据
        ProcessClipboardData(data);
    }
    
    // 设置剪贴板数据
    clipboard.SetData(myDataObject);
    
    // 设置剪贴板模式
    clipboard.Mode = ClipboardMode.Copy;  // 或 ClipboardMode.Cut
}
```

---

#### 剪贴板字段

**文件**: `Aveva.Pdms.Shared.ClipboardFields.html`

**用途**: 定义剪贴板中存储的字段。

**典型用法**:

```csharp
// 访问剪贴板字段
ClipboardFields fields = clipboard.Fields;

// 读取特定字段
if (fields.Contains("ELEMENT_NAME"))
{
    string elementName = fields["ELEMENT_NAME"].ToString();
    Console.WriteLine($"元素名称: {elementName}");
}

// 设置字段
fields["CUSTOM_FIELD"] = "My Value";
```

---

### 2. CurrentElement - 当前元素管理

**文件**: `Aveva.Pdms.Shared.CurrentElement.html`

**用途**: 管理和访问 PDMS 中当前选中的元素，提供元素变化通知。

**关键属性**:
- `Element` - 获取当前选中的元素

**关键方法**:
- `RaiseCurrentElementChanged()` - 触发元素变化事件

**典型用法**:

```csharp
using Aveva.Pdms.Shared;
using Aveva.Pdms.Database;

// 获取当前元素
DbElement currentElement = CurrentElement.Element;

if (currentElement != null && currentElement.IsValid)
{
    Console.WriteLine($"当前元素: {currentElement.Name}");
    Console.WriteLine($"类型: {currentElement.Type}");
    
    // 显示元素信息
    ShowElementInfo(currentElement);
}
else
{
    Console.WriteLine("未选中任何元素");
}
```

---

#### CurrentElementChangedEventArgs - 元素变化事件参数

**文件**: `Aveva.Pdms.Shared.CurrentElementChangedEventArgs.html`

**用途**: 提供当前元素变化事件的参数。

**关键属性**:
- `Element` - 变化后的新元素

**典型用法**:

```csharp
private void OnCurrentElementChanged(object sender, CurrentElementChangedEventArgs e)
{
    DbElement newElement = e.Element;
    
    if (newElement != null && newElement.IsValid)
    {
        Console.WriteLine($"元素变更为: {newElement.Name}");
        
        // 更新 UI
        UpdateUIForElement(newElement);
    }
    else
    {
        Console.WriteLine("元素已清除");
        
        // 清空 UI
        ClearUI();
    }
}
```

---

#### CurrentElementChangedEventHandler - 元素变化事件处理器

**文件**: `Aveva.Pdms.Shared.CurrentElementChangedEventHandler.html`

**用途**: 定义当前元素变化事件的处理器委托。

**典型用法**:

```csharp
// 订阅事件
CurrentElement.CurrentElementChanged += OnCurrentElementChanged;

// 事件处理方法
private void OnCurrentElementChanged(object sender, CurrentElementChangedEventArgs e)
{
    // 处理元素变化
    HandleElementChange(e.Element);
}

// 取消订阅（重要！）
public void Cleanup()
{
    CurrentElement.CurrentElementChanged -= OnCurrentElementChanged;
}
```

---

### 3. DatalListing - 数据列表类

**文件**: `Aveva.Pdms.Shared.DatalListing.html`

**用途**: 表示 Datal 格式的数据列表，常用于导入/导出数据。

**关键属性**:
- `Elements` - 列表中的元素集合
- `fileName` - 文件名
- `changes` - 变更列表

**典型用法**:

```csharp
// 创建数据列表
DatalListing listing = new DatalListing();

// 设置文件名
listing.fileName = "export.datal";

// 添加元素
listing.Elements.Add(element1);
listing.Elements.Add(element2);

// 保存
listing.Save();

// 加载现有列表
DatalListing loadedListing = DatalListing.Load("import.datal");

// 遍历元素
foreach (DbElement element in loadedListing.Elements)
{
    Console.WriteLine($"元素: {element.Name}");
}
```

---

## 常见开发场景

### 场景 1: 监听当前元素变化并更新 UI

```csharp
using Aveva.Pdms.Shared;
using Aveva.Pdms.Database;
using System.Windows.Forms;

public class ElementWatcher : IDisposable
{
    private Label _statusLabel;
    private bool _disposed = false;
    
    public ElementWatcher(Label statusLabel)
    {
        _statusLabel = statusLabel;
        
        // 订阅元素变化事件
        CurrentElement.CurrentElementChanged += OnCurrentElementChanged;
        
        // 初始化显示
        UpdateStatus(CurrentElement.Element);
    }
    
    private void OnCurrentElementChanged(object sender, CurrentElementChangedEventArgs e)
    {
        // 在 UI 线程中更新
        if (_statusLabel.InvokeRequired)
        {
            _statusLabel.Invoke(new Action(() => UpdateStatus(e.Element)));
        }
        else
        {
            UpdateStatus(e.Element);
        }
    }
    
    private void UpdateStatus(DbElement element)
    {
        if (element != null && element.IsValid)
        {
            _statusLabel.Text = $"当前: {element.Name} [{element.Type}]";
            _statusLabel.ForeColor = Color.Green;
        }
        else
        {
            _statusLabel.Text = "未选中元素";
            _statusLabel.ForeColor = Color.Gray;
        }
    }
    
    public void Dispose()
    {
        if (!_disposed)
        {
            // 取消订阅
            CurrentElement.CurrentElementChanged -= OnCurrentElementChanged;
            _disposed = true;
        }
    }
}

// 使用
var watcher = new ElementWatcher(statusLabel);

// 清理时
watcher.Dispose();
```

---

### 场景 2: 实现复制/粘贴功能

```csharp
using Aveva.Pdms.Shared;
using Aveva.Pdms.Database;

public class ElementClipboardManager
{
    /// <summary>
    /// 复制元素到剪贴板
    /// </summary>
    public void CopyToClipboard(DbElement element)
    {
        if (element == null || !element.IsValid)
        {
            MessageBox.Show("没有可复制的元素");
            return;
        }
        
        try
        {
            Clipboard clipboard = Clipboard.CurrentClipboard;
            
            if (clipboard != null)
            {
                // 设置剪贴板模式为复制
                clipboard.Mode = ClipboardMode.Copy;
                
                // 将元素数据存入剪贴板
                ClipboardFields fields = clipboard.Fields;
                fields["ELEMENT_NAME"] = element.Name;
                fields["ELEMENT_TYPE"] = element.Type.ToString();
                fields["ELEMENT_DBREF"] = element.GetDatabaseReference();
                
                // 可以存储更多自定义数据
                fields["COPY_TIME"] = DateTime.Now.ToString();
                fields["COPIED_BY"] = Environment.UserName;
                
                MessageBox.Show($"已复制元素: {element.Name}");
            }
        }
        catch (Exception ex)
        {
            MessageBox.Show($"复制失败: {ex.Message}");
        }
    }
    
    /// <summary>
    /// 从剪贴板粘贴元素
    /// </summary>
    public DbElement PasteFromClipboard(DbElement targetParent)
    {
        try
        {
            Clipboard clipboard = Clipboard.CurrentClipboard;
            
            if (clipboard == null || !clipboard.HasData)
            {
                MessageBox.Show("剪贴板为空");
                return DbElement.Invalid;
            }
            
            // 读取剪贴板数据
            ClipboardFields fields = clipboard.Fields;
            
            if (!fields.Contains("ELEMENT_NAME"))
            {
                MessageBox.Show("剪贴板数据格式不正确");
                return DbElement.Invalid;
            }
            
            string elementName = fields["ELEMENT_NAME"].ToString();
            string elementType = fields["ELEMENT_TYPE"].ToString();
            
            // 创建新元素
            DbElement newElement = targetParent.AddNew(elementType);
            
            if (newElement.IsValid)
            {
                // 设置名称（可以添加后缀区分）
                newElement.SetAttribute(DbAttributeInstance.Name, 
                    $"{elementName}_COPY");
                
                // 复制其他属性...
                CopyAttributes(fields, newElement);
                
                // 保存
                Db.CurrentSession.SaveWork();
                
                MessageBox.Show($"已粘贴元素: {newElement.Name}");
                
                return newElement;
            }
            
            return DbElement.Invalid;
        }
        catch (Exception ex)
        {
            MessageBox.Show($"粘贴失败: {ex.Message}");
            return DbElement.Invalid;
        }
    }
    
    private void CopyAttributes(ClipboardFields fields, DbElement element)
    {
        // 根据实际需求复制属性
        // 这里只是示例
    }
}

// 使用
var clipboardMgr = new ElementClipboardManager();

// 复制
DbElement currentElement = CurrentElement.Element;
clipboardMgr.CopyToClipboard(currentElement);

// 粘贴
DbElement target = GetTargetElement();
DbElement pastedElement = clipboardMgr.PasteFromClipboard(target);
```

---

### 场景 3: 多插件间数据共享

```csharp
using Aveva.Pdms.Shared;

/// <summary>
/// 插件间数据共享管理器
/// </summary>
public class InterPluginDataManager
{
    private const string SHARED_DATA_KEY = "SHARED_PLUGIN_DATA";
    
    /// <summary>
    /// 向其他插件共享数据
    /// </summary>
    public void ShareData(Dictionary<string, object> data)
    {
        Clipboard clipboard = Clipboard.CurrentClipboard;
        
        if (clipboard != null)
        {
            ClipboardFields fields = clipboard.Fields;
            
            // 序列化数据到剪贴板
            foreach (var kvp in data)
            {
                fields[$"SHARED_{kvp.Key}"] = SerializeValue(kvp.Value);
            }
            
            // 标记为共享数据
            fields[SHARED_DATA_KEY] = "TRUE";
            
            Console.WriteLine($"已共享 {data.Count} 项数据");
        }
    }
    
    /// <summary>
    /// 从其他插件接收共享数据
    /// </summary>
    public Dictionary<string, object> ReceiveSharedData()
    {
        var receivedData = new Dictionary<string, object>();
        
        Clipboard clipboard = Clipboard.CurrentClipboard;
        
        if (clipboard != null && clipboard.HasData)
        {
            ClipboardFields fields = clipboard.Fields;
            
            // 检查是否为共享数据
            if (fields.Contains(SHARED_DATA_KEY) && 
                fields[SHARED_DATA_KEY].ToString() == "TRUE")
            {
                // 提取共享数据
                foreach (string key in fields.Keys)
                {
                    if (key.StartsWith("SHARED_") && key != SHARED_DATA_KEY)
                    {
                        string originalKey = key.Substring(7); // 移除 "SHARED_" 前缀
                        object value = DeserializeValue(fields[key]);
                        receivedData[originalKey] = value;
                    }
                }
                
                Console.WriteLine($"接收到 {receivedData.Count} 项共享数据");
            }
        }
        
        return receivedData;
    }
    
    private string SerializeValue(object value)
    {
        // 简单序列化（实际项目中可使用 JSON）
        return value?.ToString() ?? "";
    }
    
    private object DeserializeValue(object serialized)
    {
        // 简单反序列化
        return serialized?.ToString();
    }
}

// 插件 A: 发送数据
var dataManager = new InterPluginDataManager();
var dataToShare = new Dictionary<string, object>
{
    { "PIPE_NAME", "100-P-001" },
    { "DIAMETER", 100.0 },
    { "MATERIAL", "CS" }
};
dataManager.ShareData(dataToShare);

// 插件 B: 接收数据
var receivedData = dataManager.ReceiveSharedData();

if (receivedData.ContainsKey("PIPE_NAME"))
{
    string pipeName = receivedData["PIPE_NAME"].ToString();
    Console.WriteLine($"接收到管道名称: {pipeName}");
}
```

---

### 场景 4: 导出/导入 Datal 列表

```csharp
using Aveva.Pdms.Shared;
using Aveva.Pdms.Database;

public class DatalExportImportManager
{
    /// <summary>
    /// 导出元素列表为 Datal 格式
    /// </summary>
    public void ExportToDatal(List<DbElement> elements, string filePath)
    {
        if (elements == null || elements.Count == 0)
        {
            MessageBox.Show("没有可导出的元素");
            return;
        }
        
        try
        {
            // 创建数据列表
            DatalListing listing = new DatalListing();
            listing.fileName = Path.GetFileName(filePath);
            
            // 添加元素
            foreach (var element in elements)
            {
                if (element.IsValid)
                {
                    listing.Elements.Add(element);
                }
            }
            
            // 保存到文件
            listing.Save(filePath);
            
            MessageBox.Show($"成功导出 {listing.Elements.Count} 个元素到:\n{filePath}");
        }
        catch (Exception ex)
        {
            MessageBox.Show($"导出失败: {ex.Message}");
        }
    }
    
    /// <summary>
    /// 从 Datal 文件导入元素列表
    /// </summary>
    public List<DbElement> ImportFromDatal(string filePath)
    {
        var importedElements = new List<DbElement>();
        
        if (!File.Exists(filePath))
        {
            MessageBox.Show($"文件不存在: {filePath}");
            return importedElements;
        }
        
        try
        {
            // 加载数据列表
            DatalListing listing = DatalListing.Load(filePath);
            
            // 处理导入的元素
            foreach (DbElement element in listing.Elements)
            {
                if (element.IsValid)
                {
                    importedElements.Add(element);
                }
            }
            
            MessageBox.Show($"成功导入 {importedElements.Count} 个元素");
        }
        catch (Exception ex)
        {
            MessageBox.Show($"导入失败: {ex.Message}");
        }
        
        return importedElements;
    }
}

// 使用
var manager = new DatalExportImportManager();

// 导出
List<DbElement> elementsToExport = GetSelectedElements();
manager.ExportToDatal(elementsToExport, @"C:\Export\my_elements.datal");

// 导入
List<DbElement> importedElements = manager.ImportFromDatal(@"C:\Import\data.datal");

foreach (var element in importedElements)
{
    Console.WriteLine($"导入: {element.Name}");
}
```

---

### 场景 5: 实时监控元素变化并记录日志

```csharp
using Aveva.Pdms.Shared;
using Aveva.Pdms.Database;
using System.IO;

public class ElementChangeLogger : IDisposable
{
    private StreamWriter _logWriter;
    private bool _disposed = false;
    private int _changeCount = 0;
    
    public ElementChangeLogger(string logFilePath)
    {
        // 创建日志文件
        _logWriter = new StreamWriter(logFilePath, true);
        _logWriter.AutoFlush = true;
        
        // 写入日志头
        _logWriter.WriteLine($"=== 元素变化日志开始于 {DateTime.Now} ===");
        
        // 订阅事件
        CurrentElement.CurrentElementChanged += OnElementChanged;
        
        Console.WriteLine($"元素变化日志已启动: {logFilePath}");
    }
    
    private void OnElementChanged(object sender, CurrentElementChangedEventArgs e)
    {
        _changeCount++;
        
        DbElement element = e.Element;
        string timestamp = DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss.fff");
        
        if (element != null && element.IsValid)
        {
            // 记录元素信息
            string logEntry = $"[{timestamp}] #{_changeCount} " +
                            $"元素变更: {element.Name} " +
                            $"[类型: {element.Type}] " +
                            $"[所有者: {element.Owner().Name}]";
            
            _logWriter.WriteLine(logEntry);
            Console.WriteLine(logEntry);
        }
        else
        {
            // 记录元素清除
            string logEntry = $"[{timestamp}] #{_changeCount} 元素已清除";
            _logWriter.WriteLine(logEntry);
            Console.WriteLine(logEntry);
        }
    }
    
    public void Dispose()
    {
        if (!_disposed)
        {
            // 取消订阅
            CurrentElement.CurrentElementChanged -= OnElementChanged;
            
            // 写入日志尾
            _logWriter.WriteLine($"=== 日志结束，共记录 {_changeCount} 次变化 ===");
            
            // 关闭文件
            _logWriter.Close();
            _logWriter.Dispose();
            
            _disposed = true;
            
            Console.WriteLine($"日志已保存，共记录 {_changeCount} 次变化");
        }
    }
}

// 使用
var logger = new ElementChangeLogger(@"C:\Logs\element_changes.log");

// ... 用户操作，自动记录 ...

// 程序退出时清理
logger.Dispose();
```

---

## 最佳实践

### ✅ 推荐做法

1. **始终取消事件订阅**
   ```csharp
   public class MyPlugin : IDisposable
   {
       public MyPlugin()
       {
           CurrentElement.CurrentElementChanged += OnElementChanged;
       }
       
       public void Dispose()
       {
           // 重要：取消订阅，防止内存泄漏
           CurrentElement.CurrentElementChanged -= OnElementChanged;
       }
   }
   ```

2. **检查元素有效性**
   ```csharp
   private void OnElementChanged(object sender, CurrentElementChangedEventArgs e)
   {
       DbElement element = e.Element;
       
       // 始终检查有效性
       if (element != null && element.IsValid)
       {
           // 安全使用元素
           ProcessElement(element);
       }
       else
       {
           // 处理元素为空的情况
           HandleNoSelection();
       }
   }
   ```

3. **使用线程安全的 UI 更新**
   ```csharp
   private void OnElementChanged(object sender, CurrentElementChangedEventArgs e)
   {
       // 检查是否需要跨线程调用
       if (myControl.InvokeRequired)
       {
           myControl.Invoke(new Action(() => UpdateUI(e.Element)));
       }
       else
       {
           UpdateUI(e.Element);
       }
   }
   ```

4. **剪贴板操作前检查数据**
   ```csharp
   Clipboard clipboard = Clipboard.CurrentClipboard;
   
   if (clipboard != null && clipboard.HasData)
   {
       // 安全读取
       var data = clipboard.GetData();
   }
   else
   {
       MessageBox.Show("剪贴板为空");
   }
   ```

### ❌ 避免的做法

1. **不要忘记取消事件订阅**
   ```csharp
   // 坏: 导致内存泄漏
   public MyPlugin()
   {
       CurrentElement.CurrentElementChanged += OnElementChanged;
       // 从未取消订阅
   }
   
   // 好: 正确清理
   public void Dispose()
   {
       CurrentElement.CurrentElementChanged -= OnElementChanged;
   }
   ```

2. **不要假设剪贴板一定有数据**
   ```csharp
   // 坏: 可能抛出异常
   var data = Clipboard.CurrentClipboard.GetData();
   
   // 好: 先检查
   var clipboard = Clipboard.CurrentClipboard;
   if (clipboard != null && clipboard.HasData)
   {
       var data = clipboard.GetData();
   }
   ```

3. **不要在事件处理器中执行耗时操作**
   ```csharp
   // 坏: 阻塞 UI
   private void OnElementChanged(object sender, CurrentElementChangedEventArgs e)
   {
       HeavyProcessing(e.Element);  // 慢
   }
   
   // 好: 异步处理
   private async void OnElementChanged(object sender, CurrentElementChangedEventArgs e)
   {
       await Task.Run(() => HeavyProcessing(e.Element));
   }
   ```

---

## 常见问题排查

### 问题 1: 事件处理器被多次调用

**原因**: 重复订阅事件

**解决**:
```csharp
// 确保只订阅一次
private bool _subscribed = false;

public void Subscribe()
{
    if (!_subscribed)
    {
        CurrentElement.CurrentElementChanged += OnElementChanged;
        _subscribed = true;
    }
}
```

---

### 问题 2: 剪贴板数据丢失

**原因**: 其他程序覆盖了剪贴板

**解决**:
```csharp
// 在使用前检查数据是否仍然有效
Clipboard clipboard = Clipboard.CurrentClipboard;

if (clipboard != null && clipboard.HasData)
{
    // 立即读取并使用
    var data = clipboard.GetData();
    ProcessData(data);
}
```

---

### 问题 3: 元素变化事件不触发

**原因**: 事件订阅已取消或对象已销毁

**解决**:
```csharp
// 检查订阅状态
public bool IsSubscribed { get; private set; }

public void Subscribe()
{
    CurrentElement.CurrentElementChanged += OnElementChanged;
    IsSubscribed = true;
}

// 定期检查
if (!IsSubscribed)
{
    Subscribe();
}
```

---

## 参考文档

使用 `aveva-apidoc-index` Skill 查阅:
- `Aveva.Pdms.Shared.Clipboard.html` - Clipboard 类详情
- `Aveva.Pdms.Shared.CurrentElement.html` - CurrentElement 类详情
- `Aveva.Pdms.Shared.CurrentElementChangedEventArgs.html` - 事件参数
- `Aveva.Pdms.Shared.DatalListing.html` - 数据列表类

## 相关 Skills

- `aveva-apidoc-index`: API 文档检索
- `aveva-pdms-database`: 数据库操作（元素访问）
- `aveva-appframework-core`: 插件框架集成
- `aveva-pdms-utilities`: 实用工具（配合使用）
