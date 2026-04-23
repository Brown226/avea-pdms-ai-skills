---
name: aveva-appframework-core
description: AVEVA ApplicationFramework 核心框架开发指南。提供插件开发、服务管理、UI 组件使用的详细指导和代码示例。Use when: (1) 开发 PDMS/E3D 插件需要继承 Addin 类, (2) 使用 AddinManager 管理插件生命周期, (3) 创建工具栏按钮、菜单等 UI 组件, (4) 实现 Command 和 CommandExecutor, (5) 管理应用程序设置和配置。
version: 1.0.0
depends_on:
  - aveva-apidoc-index
---

# AVEVA ApplicationFramework 核心开发指南

## 概述

本 Skill 提供 AVEVA ApplicationFramework 的详细开发指导,包括插件架构、服务管理和 Presentation UI 框架的最佳实践。

## 核心概念

### 1. 插件架构 (Addin System)

AVEVA PDMS 采用插件化架构,所有扩展功能都通过 Addin 实现。

**关键类:**
- `Addin` (abstract) - 插件基类
- `IAddin` (interface) - 插件接口
- `AddinManager` - 插件管理器(单例)

**插件生命周期:**
```
Load → Start → Running → Stop → Unload
```

### 2. 命令系统 (Command Pattern)

采用命令模式分离 UI 和业务逻辑:

```
ButtonTool (UI) → Command (抽象) → CommandExecutor (具体实现)
```

**关键类:**
- `Command` (abstract) - 命令基类
- `CommandExecutor` (abstract) - 命令执行器
- `CommandManager` - 命令注册和管理
- `ButtonTool` - 按钮 UI 组件

### 3. 服务定位器 (Service Locator)

通过 `ServiceManager` 实现松耦合的服务访问:

```csharp
// 注册服务
ServiceManager.Instance.AddService(typeof(IMyService), myServiceInstance);

// 获取服务
IMyService service = (IMyService)ServiceManager.Instance.GetService(typeof(IMyService));
```

## 快速开始:创建第一个 PDMS 插件

### 步骤 1: 创建插件类

```csharp
using Aveva.ApplicationFramework;
using Aveva.ApplicationFramework.Presentation;

namespace MyPdmsPlugin
{
    public class MyPlugin : Addin
    {
        private CommandManager _commandManager;
        
        public override void Start()
        {
            base.Start();
            
            // 获取 CommandManager 服务
            _commandManager = (CommandManager)ServiceManager.Instance.GetService(
                typeof(CommandManager));
            
            // 注册命令
            RegisterCommands();
            
            // 创建 UI
            CreateToolbar();
        }
        
        public override void Stop()
        {
            // 清理资源
            base.Stop();
        }
        
        private void RegisterCommands()
        {
            // 创建并注册命令
            var myCommand = new MyCustomCommand();
            _commandManager.Commands.Add(myCommand);
        }
        
        private void CreateToolbar()
        {
            // 获取 CommandBarManager
            var cbManager = (CommandBarManager)ServiceManager.Instance.GetService(
                typeof(CommandBarManager));
            
            // 创建或获取工具栏
            var toolbar = cbManager.CommandBars["MyToolbar"];
            if (toolbar == null)
            {
                toolbar = new CommandBar("MyToolbar", "我的工具栏");
                cbManager.CommandBars.Add(toolbar);
            }
            
            // 创建按钮
            var button = new ButtonTool("MyButton");
            button.Caption = "执行操作";
            button.Tooltip = "点击执行自定义操作";
            button.Command = _commandManager.Commands["MyCommand"];
            
            // 添加到工具栏
            toolbar.Tools.Add(button);
        }
    }
}
```

### 步骤 2: 创建命令类

```csharp
using Aveva.ApplicationFramework.Presentation;

public class MyCustomCommand : Command
{
    public MyCustomCommand() : base("MyCommand")
    {
        this.Caption = "我的命令";
        this.Description = "执行自定义操作";
    }
    
    public override bool CanExecute(object parameter)
    {
        // 判断命令是否可执行
        return true;
    }
}

public class MyCommandExecutor : CommandExecutor
{
    public MyCommandExecutor(Command command) : base(command)
    {
    }
    
    public override void Execute(object parameter)
    {
        // 执行具体业务逻辑
        MessageBox.Show("命令执行成功!");
    }
}
```

### 步骤 3: 创建命令执行器

```csharp
// 在插件的 RegisterCommands 方法中关联
var myCommand = new MyCustomCommand();
var executor = new MyCommandExecutor(myCommand);
myCommand.AttachExecutor(executor);
_commandManager.Commands.Add(myCommand);
```

## 常用 UI 组件示例

### 1. 下拉框工具 (ComboBoxTool)

```csharp
var comboTool = new ComboBoxTool("MyCombo");
comboTool.Caption = "选择选项:";
comboTool.Editable = false;

// 添加选项
var valueList = new ValueList();
valueList.Add(new ValueListItem("选项1", "value1"));
valueList.Add(new ValueListItem("选项2", "value2"));
comboTool.ValueList = valueList;

// 监听值变化
comboTool.ToolValueChanged += (sender, e) =>
{
    string selectedValue = comboTool.SelectedValue.ToString();
    // 处理选择变化
};

toolbar.Tools.Add(comboTool);
```

### 2. 停靠窗口 (DockedWindow)

```csharp
using Aveva.ApplicationFramework.Presentation;

// 创建窗口管理器
var windowManager = (WindowManager)ServiceManager.Instance.GetService(
    typeof(WindowManager));

// 创建自定义窗口
var myWindow = new MyCustomDockedWindow();
myWindow.Caption = "我的面板";
myWindow.Key = "MyDockedWindow";

// 显示窗口
windowManager.Windows.Add(myWindow);
myWindow.Show();

// 自定义窗口类
public class MyCustomDockedWindow : DockedWindow
{
    private UserControl _contentControl;
    
    public MyCustomDockedWindow()
    {
        _contentControl = new MyUserControl();
        this.Control = _contentControl; // 设置窗口内容
    }
}
```

### 3. 状态栏更新

```csharp
var statusBar = (StatusBar)ServiceManager.Instance.GetService(typeof(StatusBar));
if (statusBar != null)
{
    // 创建状态栏面板
    var panel = new StatusBarTextPanel();
    panel.Text = "就绪";
    statusBar.Panels.Add(panel);
    
    // 更新状态
    panel.Text = "正在处理...";
}
```

## 配置管理

### 使用 SettingsManager

```csharp
using Aveva.ApplicationFramework;

// 获取设置管理器
var settingsManager = SettingsManager.Instance;

// 读取设置
string mySetting = settingsManager.GetValue("MyGroup", "MyKey", "默认值");

// 保存设置
settingsManager.SetValue("MyGroup", "MyKey", "新值");
settingsManager.Save(); // 持久化到磁盘
```

## 最佳实践

### ✅ 推荐做法

1. **始终检查服务是否存在**
   ```csharp
   var service = ServiceManager.Instance.GetService(typeof(IMyService));
   if (service != null)
   {
       // 使用服务
   }
   ```

2. **在 Stop() 中清理资源**
   ```csharp
   public override void Stop()
   {
       // 移除事件订阅
       // 释放非托管资源
       // 保存用户设置
       base.Stop();
   }
   ```

3. **使用命令模式而非直接事件处理**
   - 便于测试
   - 支持命令启用/禁用状态
   - 可以绑定到多个 UI 元素

4. **国际化支持**
   ```csharp
   // 使用 ResourceManager
   var resourceManager = (ResourceManager)ServiceManager.Instance.GetService(
       typeof(ResourceManager));
   string localizedText = resourceManager.GetString("MyResourceKey");
   ```

### ❌ 避免的做法

1. **不要在插件中直接使用静态全局变量**
   - 使用 SettingsManager 存储状态

2. **不要阻塞 UI 线程**
   - 耗时操作使用后台线程
   - 完成后通过 Invoke 更新 UI

3. **不要硬编码路径或配置**
   - 使用 SettingsManager 或配置文件

## 常见问题排查

### 问题 1: 插件加载失败

**症状**: 插件未出现在 PDMS 中

**排查步骤**:
1. 检查 DLL 是否在正确的目录
2. 检查 `Addins.xml` 配置文件
3. 查看 PDMS 日志文件
4. 确保继承了 `Addin` 类并重写了 `Start()`

### 问题 2: 按钮点击无响应

**症状**: 按钮显示但点击无效

**排查步骤**:
1. 确认 Command 已正确注册
2. 确认 CommandExecutor 已附加到 Command
3. 检查 `CanExecute()` 是否返回 true
4. 验证 Command 的 Key 与 ButtonTool.Command 匹配

### 问题 3: 服务获取为 null

**症状**: `GetService()` 返回 null

**排查步骤**:
1. 确认服务已注册
2. 检查服务注册时机(应在获取之前)
3. 验证服务类型是否正确

## 参考文档

使用 `aveva-apidoc-index` Skill 查阅:
- `Aveva.ApplicationFramework.Addin.html` - Addin 类详情
- `Aveva.ApplicationFramework.Presentation.Command.html` - Command 类详情
- `Aveva.ApplicationFramework.Presentation.ButtonTool.html` - ButtonTool 详情

## 相关 Skills

- `aveva-apidoc-index`: API 文档检索
- `aveva-pdms-database`: 数据库操作
- `aveva-pdms-design`: 设计模块开发
