---
name: aveva-pdms-utilities
description: AVEVA PDMS/E3D 实用工具模块开发指南。提供命令行交互 (CommandLine)、消息处理 (Messaging)、PML 变量访问、异常处理等核心工具的详细说明和代码示例。Use when: (1) 需要执行 PML 命令, (2) 读写 PML 变量, (3) 处理错误和异常, (4) 刷新表单界面, (5) 使用消息系统通信, (6) 队列管理或追踪调试, (7) 开发需要工具支持的插件。
version: 1.0.0
depends_on:
  - aveva-apidoc-index
  - aveva-appframework-core
---

# AVEVA PDMS Utilities 模块开发指南

## 概述

`Aveva.Pdms.Utilities` 命名空间提供了 PDMS 开发中的实用工具类，主要用于：
- **命令行交互**：执行 PML 命令、读写 PML 变量
- **消息处理**：跨模块通信、异常处理
- **界面刷新**：表单更新、视图刷新
- **队列管理**：任务队列、异步操作

**文档位置**: `chm_extract_utilities/`
**主命名空间**: `Aveva.Pdms.Utilities`
**子命名空间**: 
- `Aveva.Pdms.Utilities.CommandLine` - 命令行操作
- `Aveva.Pdms.Utilities.Messaging` - 消息系统

## 核心类索引

### 1. CommandLine.Command - 命令行命令类

**文件**: `Aveva.Pdms.Utilities.CommandLine.Command.html`

**用途**: 提供执行 PML 命令、访问 PML 变量的静态方法，是与 PDMS PML 环境交互的主要接口。

**关键方法**:

| 方法 | 说明 | 返回值 |
|-----|------|-------|
| `Run(string command)` | 执行 PML 命令并返回结果 | `string` |
| `RunInPdms(string command)` | 在 PDMS 环境中执行命令 | `void` |
| `Queue(string command)` | 将命令加入队列延迟执行 | `void` |
| `Update()` | 刷新 PDMS 界面 | `void` |
| `GetPMLVariableString(string varName)` | 获取字符串类型的 PML 变量 | `string` |
| `GetPMLVariableReal(string varName)` | 获取实数类型的 PML 变量 | `double` |
| `GetPMLVariableBoolean(string varName)` | 获取布尔类型的 PML 变量 | `bool` |
| `CreateCommand(string command)` | 创建命令对象 | `object` |
| `FormRefresh()` | 刷新当前表单 | `void` |

**属性**:
- `CommandString` - 当前命令字符串
- `Result` - 最后执行结果
- `Error` - 错误信息

---

#### 典型用法

##### 1. 执行 PML 命令

```csharp
using Aveva.Pdms.Utilities.CommandLine;

// 简单执行命令
string result = Command.Run("VAR!!MYVAR = 'Hello World'");
Console.WriteLine($"执行结果: {result}");

// 查询元素数量
string countResult = Command.Run("COUNT ALL");
int count = int.Parse(countResult);
Console.WriteLine($"元素数量: {count}");

// 设置变量
Command.Run("VAR!!PIPE_NAME = '100-P-001'");

// 获取变量值
string pipeName = Command.GetPMLVariableString("!!PIPE_NAME");
Console.WriteLine($"管道名称: {pipeName}");
```

##### 2. 在 PDMS 环境中执行命令

```csharp
// RunInPdms 不会返回结果，但会在 PDMS 上下文中执行
Command.RunInPdms("NEW WORK /SITE-001");

// 适用于不需要返回值的操作
Command.RunInPdms("HIERARCHY");  // 显示层次结构
```

##### 3. 读取 PML 变量

```csharp
// 读取字符串变量
string userName = Command.GetPMLVariableString("!!USERNAME");
string currentDb = Command.GetPMLVariableString("!!DB");

// 读取数值变量
double tolerance = Command.GetPMLVariableReal("!!TOLERANCE");
int maxItems = (int)Command.GetPMLVariableReal("!!MAX_ITEMS");

// 读取布尔变量
bool isDesignMode = Command.GetPMLVariableBoolean("!!DESIGN_MODE");
bool hasSelection = Command.GetPMLVariableBoolean("!!HAS_SELECTION");

Console.WriteLine($"用户: {userName}");
Console.WriteLine($"数据库: {currentDb}");
Console.WriteLine($"公差: {tolerance}");
Console.WriteLine($"设计模式: {isDesignMode}");
```

##### 4. 写入 PML 变量

```csharp
// 通过 Run 命令设置变量
Command.Run("VAR!!MY_STRING = 'Test Value'");
Command.Run("VAR!!MY_NUMBER = 123.45");
Command.Run("VAR!!MY_FLAG = TRUE");

// 验证设置
string value = Command.GetPMLVariableString("!!MY_STRING");
double number = Command.GetPMLVariableReal("!!MY_NUMBER");
bool flag = Command.GetPMLVariableBoolean("!!MY_FLAG");
```

##### 5. 刷新界面

```csharp
// 修改数据后刷新表单
ModifyElementData();
Command.FormRefresh();  // 刷新当前表单显示

// 或者使用 Update 刷新整个界面
Command.Update();
```

##### 6. 命令队列

```csharp
// 将多个命令加入队列，批量执行
Command.Queue("VAR!!STEP1 = 'Processing...'");
Command.Queue("VAR!!STEP2 = 'Almost done...'");
Command.Queue("VAR!!STEP3 = 'Complete!'");

// 队列会在适当时机自动执行
// 或者手动触发
Command.Update();
```

##### 7. 错误处理

```csharp
try
{
    string result = Command.Run("INVALID_COMMAND_HERE");
    
    // 检查是否有错误
    if (!string.IsNullOrEmpty(Command.Error))
    {
        Console.WriteLine($"命令执行出错: {Command.Error}");
    }
    else
    {
        Console.WriteLine($"执行成功: {result}");
    }
}
catch (Exception ex)
{
    Console.WriteLine($"异常: {ex.Message}");
}
```

---

### 2. Messaging - 消息系统

**文件**: `Aveva.Pdms.Utilities.Messaging.html`

**用途**: 提供跨模块的消息传递机制，用于插件间通信和事件通知。

**关键组件**:

#### IMessage 接口

**文件**: `Aveva.Pdms.Utilities.Messaging.IMessage.html`

**用途**: 定义消息的基本接口。

**关键方法**:
- `PassObjectToCPP(object obj)` - 将对象传递给 C++ 层

#### MessageConvert - 消息转换类

**文件**: `Aveva.Pdms.Utilities.Messaging.MessageConvert.html`

**用途**: 提供消息格式转换功能。

#### PdmsException - PDMS 异常类

**文件**: `Aveva.Pdms.Utilities.Messaging.PdmsException.html`

**用途**: 表示 PDMS 特定的异常。

**属性**:
- `Error` - 错误信息

---

#### 典型用法

##### 1. 发送消息

```csharp
using Aveva.Pdms.Utilities.Messaging;

// 创建消息
IMessage message = CreateMessage("MyMessageType");

// 设置消息内容
message.PassObjectToCPP(dataObject);

// 发送消息（具体方式取决于实现）
SendMessage(message);
```

##### 2. 处理 PDMS 异常

```csharp
try
{
    // 执行可能失败的操作
    PerformDatabaseOperation();
}
catch (PdmsException ex)
{
    // 捕获 PDMS 特定异常
    Console.WriteLine($"PDMS 错误: {ex.Error}");
    
    // 记录日志
    Log.Error(ex.Error);
    
    // 通知用户
    MessageBox.Show($"操作失败: {ex.Error}", "错误", 
                    MessageBoxButtons.OK, MessageBoxIcon.Error);
}
catch (Exception ex)
{
    // 捕获其他异常
    Console.WriteLine($"通用错误: {ex.Message}");
}
```

##### 3. 消息转换

```csharp
// 转换消息格式
object convertedData = MessageConvert.Convert(sourceData, targetType);

// 序列化/反序列化
string serialized = MessageConvert.Serialize(dataObject);
object deserialized = MessageConvert.Deserialize(serialized);
```

---

## 常见开发场景

### 场景 1: 插件中执行 PML 初始化

```csharp
using Aveva.ApplicationFramework;
using Aveva.Pdms.Utilities.CommandLine;

public class MyPlugin : Addin
{
    public override void Start()
    {
        base.Start();
        
        // 初始化 PML 变量
        InitializePMLVariables();
        
        // 注册命令
        RegisterCommands();
    }
    
    private void InitializePMLVariables()
    {
        // 设置插件版本
        Command.Run("VAR!!PLUGIN_VERSION = '1.0.0'");
        
        // 设置配置标志
        Command.Run("VAR!!PLUGIN_INITIALIZED = TRUE");
        
        // 验证初始化
        bool initialized = Command.GetPMLVariableBoolean("!!PLUGIN_INITIALIZED");
        
        if (initialized)
        {
            Console.WriteLine("插件初始化成功");
        }
    }
}
```

---

### 场景 2: 批量处理元素并显示进度

```csharp
public void ProcessElementsWithProgress(List<DbElement> elements)
{
    int total = elements.Count;
    int processed = 0;
    
    foreach (var element in elements)
    {
        try
        {
            // 处理元素
            ProcessSingleElement(element);
            
            processed++;
            
            // 更新进度（每 10 个元素更新一次）
            if (processed % 10 == 0)
            {
                double progress = (double)processed / total * 100;
                
                // 设置 PML 进度变量
                Command.Run($"VAR!!PROGRESS = {progress:F1}");
                Command.Run($"VAR!!PROGRESS_TEXT = '{processed}/{total}'");
                
                // 刷新界面显示进度
                Command.FormRefresh();
                
                Console.WriteLine($"进度: {progress:F1}% ({processed}/{total})");
            }
        }
        catch (Exception ex)
        {
            Console.WriteLine($"处理元素 {element.Name} 失败: {ex.Message}");
        }
    }
    
    // 完成
    Command.Run("VAR!!PROGRESS = 100");
    Command.Run("VAR!!PROGRESS_TEXT = '完成!'");
    Command.FormRefresh();
    
    MessageBox.Show($"处理完成! 共处理 {processed} 个元素");
}
```

---

### 场景 3: 从 PML 读取配置

```csharp
public class PluginConfig
{
    public string OutputPath { get; set; }
    public bool AutoSave { get; set; }
    public double Tolerance { get; set; }
    public int MaxRetries { get; set; }
    
    public static PluginConfig LoadFromPML()
    {
        var config = new PluginConfig();
        
        try
        {
            // 从 PML 变量读取配置
            config.OutputPath = Command.GetPMLVariableString("!!CONFIG_OUTPUT_PATH");
            config.AutoSave = Command.GetPMLVariableBoolean("!!CONFIG_AUTO_SAVE");
            config.Tolerance = Command.GetPMLVariableReal("!!CONFIG_TOLERANCE");
            config.MaxRetries = (int)Command.GetPMLVariableReal("!!CONFIG_MAX_RETRIES");
            
            // 设置默认值（如果变量为空）
            if (string.IsNullOrEmpty(config.OutputPath))
            {
                config.OutputPath = @"C:\PDMS\Output";
                Command.Run("VAR!!CONFIG_OUTPUT_PATH = 'C:\\PDMS\\Output'");
            }
            
            if (config.Tolerance <= 0)
            {
                config.Tolerance = 0.001;
                Command.Run("VAR!!CONFIG_TOLERANCE = 0.001");
            }
        }
        catch (Exception ex)
        {
            Console.WriteLine($"读取配置失败: {ex.Message}");
            // 返回默认配置
            return GetDefaultConfig();
        }
        
        return config;
    }
    
    private static PluginConfig GetDefaultConfig()
    {
        return new PluginConfig
        {
            OutputPath = @"C:\PDMS\Output",
            AutoSave = true,
            Tolerance = 0.001,
            MaxRetries = 3
        };
    }
}

// 使用
PluginConfig config = PluginConfig.LoadFromPML();
Console.WriteLine($"输出路径: {config.OutputPath}");
Console.WriteLine($"自动保存: {config.AutoSave}");
```

---

### 场景 4: 执行复杂的 PML 脚本

```csharp
public string ExecutePMLScript(string scriptPath)
{
    if (!File.Exists(scriptPath))
    {
        throw new FileNotFoundException($"脚本文件不存在: {scriptPath}");
    }
    
    try
    {
        // 读取脚本内容
        string script = File.ReadAllText(scriptPath);
        
        // 执行脚本
        string result = Command.Run(script);
        
        // 检查结果
        if (!string.IsNullOrEmpty(Command.Error))
        {
            throw new InvalidOperationException($"脚本执行错误: {Command.Error}");
        }
        
        return result;
    }
    catch (Exception ex)
    {
        Console.WriteLine($"执行脚本失败: {ex.Message}");
        throw;
    }
}

// 使用
string result = ExecutePMLScript(@"C:\Scripts\my_script.pml");
Console.WriteLine($"脚本执行结果: {result}");
```

---

### 场景 5: 与 PML 表单交互

```csharp
public void UpdatePMLForm(string formName, Dictionary<string, object> values)
{
    foreach (var kvp in values)
    {
        string fieldName = kvp.Key;
        object value = kvp.Value;
        
        // 根据类型设置不同的变量
        if (value is string strValue)
        {
            Command.Run($"VAR!!{formName}.{fieldName} = '{strValue}'");
        }
        else if (value is bool boolValue)
        {
            Command.Run($"VAR!!{formName}.{fieldName} = {(boolValue ? "TRUE" : "FALSE")}");
        }
        else if (value is double || value is float || value is int)
        {
            Command.Run($"VAR!!{formName}.{fieldName} = {value}");
        }
    }
    
    // 刷新表单
    Command.FormRefresh();
}

// 使用
var formValues = new Dictionary<string, object>
{
    { "NAME", "New Element" },
    { "DESCRIPTION", "Created by plugin" },
    { "ENABLED", true },
    { "COUNT", 42 }
};

UpdatePMLForm("MYFORM", formValues);
```

---

### 场景 6: 错误处理和日志记录

```csharp
public class SafeCommandExecutor
{
    private static readonly log4net.ILog log = log4net.LogManager.GetLogger(
        typeof(SafeCommandExecutor));
    
    public static TResult Execute<TResult>(Func<TResult> operation, 
                                           string operationName)
    {
        try
        {
            log.Info($"开始执行: {operationName}");
            
            TResult result = operation();
            
            // 检查是否有错误
            if (!string.IsNullOrEmpty(Command.Error))
            {
                log.Warn($"命令执行警告: {Command.Error}");
            }
            
            log.Info($"执行成功: {operationName}");
            return result;
        }
        catch (PdmsException ex)
        {
            log.Error($"PDMS 错误 [{operationName}]: {ex.Error}");
            throw new InvalidOperationException(
                $"PDMS 操作失败: {ex.Error}", ex);
        }
        catch (Exception ex)
        {
            log.Error($"未知错误 [{operationName}]: {ex.Message}", ex);
            throw;
        }
    }
    
    public static void Execute(Action operation, string operationName)
    {
        Execute(() => 
        {
            operation();
            return true;
        }, operationName);
    }
}

// 使用
SafeCommandExecutor.Execute(() =>
{
    Command.Run("SOME PML COMMAND");
}, "执行 PML 命令");

SafeCommandExecutor.Execute(() =>
{
    ProcessElements();
}, "处理元素");
```

---

## 最佳实践

### ✅ 推荐做法

1. **始终检查命令执行结果**
   ```csharp
   string result = Command.Run("SOME COMMAND");
   
   if (!string.IsNullOrEmpty(Command.Error))
   {
       // 处理错误
       HandleError(Command.Error);
   }
   ```

2. **使用 try-catch 包裹 PML 调用**
   ```csharp
   try
   {
       string value = Command.GetPMLVariableString("!!MY_VAR");
       // 使用 value
   }
   catch (Exception ex)
   {
       Log.Error($"读取 PML 变量失败: {ex.Message}");
   }
   ```

3. **批量操作时减少界面刷新**
   ```csharp
   // 坏: 每次循环都刷新
   foreach (var item in items)
   {
       ProcessItem(item);
       Command.FormRefresh();  // 慢
   }
   
   // 好: 批量处理后刷新一次
   foreach (var item in items)
   {
       ProcessItem(item);
   }
   Command.FormRefresh();  // 快
   ```

4. **使用有意义的 PML 变量名**
   ```csharp
   // 好
   Command.Run("VAR!!PLUGIN_PROGRESS = 50");
   
   // 避免
   Command.Run("VAR!!X = 50");  // 不清晰
   ```

5. **缓存频繁读取的 PML 变量**
   ```csharp
   // 如果多次使用同一个变量，缓存起来
   string dbName = Command.GetPMLVariableString("!!DB");
   
   // 后续直接使用缓存值
   UseDatabase(dbName);
   ValidateDatabase(dbName);
   ```

### ❌ 避免的做法

1. **不要忽略错误信息**
   ```csharp
   // 坏
   Command.Run("SOME COMMAND");
   // 没有检查 Command.Error
   
   // 好
   string result = Command.Run("SOME COMMAND");
   if (!string.IsNullOrEmpty(Command.Error))
   {
       HandleError(Command.Error);
   }
   ```

2. **不要在循环中执行大量 PML 命令**
   ```csharp
   // 坏: 性能差
   foreach (var item in items)
   {
       Command.Run($"PROCESS {item}");  // 每次都调用 PML
   }
   
   // 好: 批量处理
   string batchScript = BuildBatchScript(items);
   Command.Run(batchScript);  // 一次性执行
   ```

3. **不要硬编码 PML 变量名**
   ```csharp
   // 坏
   string value = Command.GetPMLVariableString("!!HARDCODED_VAR");
   
   // 好: 使用常量
   public const string PML_VAR_CONFIG = "!!CONFIG_VALUE";
   string value = Command.GetPMLVariableString(PML_VAR_CONFIG);
   ```

4. **不要假设 PML 变量一定存在**
   ```csharp
   // 坏: 可能抛出异常
   string value = Command.GetPMLVariableString("!!MAYBE_NOT_EXIST");
   
   // 好: 先检查或使用默认值
   string value;
   try
   {
       value = Command.GetPMLVariableString("!!MAYBE_NOT_EXIST");
   }
   catch
   {
       value = "default_value";
   }
   ```

---

## 常见问题排查

### 问题 1: Command.Run 返回空字符串

**原因**: 命令执行失败或命令本身不返回值

**解决**:
```csharp
string result = Command.Run("SOME COMMAND");

if (string.IsNullOrEmpty(result))
{
    // 检查是否有错误
    if (!string.IsNullOrEmpty(Command.Error))
    {
        Console.WriteLine($"错误: {Command.Error}");
    }
    else
    {
        Console.WriteLine("命令执行成功但无返回值");
    }
}
```

---

### 问题 2: PML 变量读取失败

**原因**: 变量未定义或作用域不正确

**解决**:
```csharp
// 先检查变量是否存在
try
{
    string value = Command.GetPMLVariableString("!!MY_VAR");
    
    if (string.IsNullOrEmpty(value))
    {
        // 变量存在但为空，设置默认值
        Command.Run("VAR!!MY_VAR = 'default'");
        value = "default";
    }
}
catch
{
    // 变量不存在，创建它
    Command.Run("VAR!!MY_VAR = 'default'");
}
```

---

### 问题 3: FormRefresh 不生效

**原因**: 当前没有活动表单或刷新时机不对

**解决**:
```csharp
// 确保在主线程中刷新
System.Windows.Forms.Application.DoEvents();
Command.FormRefresh();

// 或者使用 Update 进行更全面的刷新
Command.Update();
```

---

### 问题 4: 命令执行顺序错误

**原因**: 某些命令需要在前一个命令完成后才能执行

**解决**:
```csharp
// 顺序执行，等待每个命令完成
Command.Run("STEP1_COMMAND");
// 确认第一步完成
if (string.IsNullOrEmpty(Command.Error))
{
    Command.Run("STEP2_COMMAND");
}

// 或使用队列确保顺序
Command.Queue("STEP1_COMMAND");
Command.Queue("STEP2_COMMAND");
Command.Update();  // 按顺序执行
```

---

## 参考文档

使用 `aveva-apidoc-index` Skill 查阅:
- `Aveva.Pdms.Utilities.CommandLine.Command.html` - CommandLine.Command 类详情
- `Aveva.Pdms.Utilities.Messaging.html` - Messaging 命名空间
- `Aveva.Pdms.Utilities.Messaging.PdmsException.html` - 异常类

## 相关 Skills

- `aveva-apidoc-index`: API 文档检索
- `aveva-appframework-core`: 插件框架集成
- `aveva-pdms-database`: 数据库操作（常配合使用）
- `aveva-pdms-shared`: 共享组件（消息传递）
