---
name: aveva-pdms-geometry
description: AVEVA PDMS/E3D 几何计算库开发指南。提供二维/三维几何类(Position, Orientation, Vector)、角度计算(D2Angle)、弧线(D2Arc)等数学运算的详细说明和代码示例。Use when: (1) 执行位置、方向、向量计算, (2) 进行角度转换和三角函数计算, (3) 处理二维弧线和几何图形, (4) 计算距离、交点、变换, (5) 管道定位和设备对齐, (6) 开发需要几何计算的插件。
version: 1.0.0
depends_on:
  - aveva-apidoc-index
---

# AVEVA PDMS Maths.Geometry 模块开发指南

## 概述

`Aveva.Pdms.Maths.Geometry` 命名空间提供了 PDMS 的几何计算库,包含二维和三维几何类、角度计算、向量运算等核心数学功能。这是进行位置计算、设备对齐、管道布线等操作的基础。

**文档位置**: `chm_extract_geometry/`
**主命名空间**: `Aveva.Pdms.Maths.Geometry`
**程序集**: `Aveva.Pdms.Maths.Geometry.dll`

## 核心类索引

### 1. D2Angle - 角度类

**文件**: `Aveva.Pdms.Maths.Geometry.D2Angle.html`

**用途**: 表示一个角度,支持弧度和度之间的转换,提供精确的三角函数计算。

**关键特性**:
- 可以用弧度或度创建
- 可以查询为弧度或度(无论用什么单位创建)
- 三角函数在接近 π/2 倍数时返回精确值(0.0, 1.0, -1.0)
- 默认容差: 1.0e-6 弧度

**关键方法**:
- `Create()` - 创建角度(多个重载)
- `Degrees()` - 获取度数
- `Radians()` - 获取弧度数
- `Sin()`, `Cos()`, `Tan()` - 三角函数
- `Normalize()` - 标准化角度
- 运算符: `+`, `-`, `*`, `==`, `!=`

**典型用法**:
```csharp
using Aveva.Pdms.Maths.Geometry;

// 创建角度
D2Angle angle1 = D2Angle.CreateDegrees(90);    // 90度
D2Angle angle2 = D2Angle.CreateRadians(Math.PI / 2);  // π/2 弧度

// 获取不同单位的值
double degrees = angle1.Degrees();      // 90.0
double radians = angle1.Radians();      // 1.570796...

// 三角函数(精确值)
double sin90 = angle1.Sin();   // 1.0 (精确)
double cos90 = angle1.Cos();   // 0.0 (精确)
double tan45 = D2Angle.CreateDegrees(45).Tan();  // 1.0

// 角度运算
D2Angle sum = angle1 + D2Angle.CreateDegrees(30);  // 120度
D2Angle diff = angle1 - D2Angle.CreateDegrees(45); // 45度

// 标准化(转换到 0-360 度范围)
D2Angle normalized = D2Angle.CreateDegrees(450).Normalize();  // 90度

// 比较
if (angle1 == D2Angle.CreateDegrees(90))
{
    Console.WriteLine("角度相等");
}
```

---

### 2. D2Arc - 二维弧线类

**文件**: `Aveva.Pdms.Maths.Geometry.D2Arc.html`

**用途**: 表示二维平面上的圆弧,提供弧线的创建、查询和几何计算功能。

**关键属性**:
- `Centre` - 圆心
- `Radius` - 半径
- `StartAngle` - 起始角度
- `EndAngle` - 结束角度
- `Start` - 起点坐标
- `End` - 终点坐标
- `Length` - 弧长
- `Height` - 弧高
- `Bulge` - 凸度

**关键方法**:
- `Create()` - 创建弧线(多个重载: 三点、圆心+角度等)
- `Clockwise()` / `Anticlockwise()` - 判断方向
- `IsCircle()` - 是否为完整圆
- `Intersects()` - 检测相交
- `From3Points()` - 从三点创建弧
- `MoveBy()` - 平移

**典型用法**:
```csharp
// 从圆心和角度创建弧
D2Position centre = new D2Position(0, 0);
double radius = 100;
D2Angle startAngle = D2Angle.CreateDegrees(0);
D2Angle endAngle = D2Angle.CreateDegrees(90);

D2Arc arc = D2Arc.Create(centre, radius, startAngle, endAngle);

// 查询属性
Console.WriteLine($"弧长: {arc.Length:F2}");
Console.WriteLine($"起点: {arc.Start}");
Console.WriteLine($"终点: {arc.End}");

// 判断方向
if (arc.Clockwise())
{
    Console.WriteLine("顺时针弧");
}
else
{
    Console.WriteLine("逆时针弧");
}

// 检查是否为完整圆
if (arc.IsCircle())
{
    Console.WriteLine("这是一个完整的圆");
}

// 从三点创建弧
D2Position p1 = new D2Position(0, 0);
D2Position p2 = new D2Position(100, 50);
D2Position p3 = new D2Position(200, 0);

D2Arc arcFromPoints = D2Arc.From3Points(p1, p2, p3);

// 检测相交
D2Line line = new D2Line(...);
if (arc.Intersects(line))
{
    Console.WriteLine("弧线与直线相交");
}

// 平移
arc.MoveBy(new D2Vector(10, 20));
```

---

## 常用几何类型(推断)

虽然 Geometry 模块的具体类文档较多,但基于 PDMS 的标准几何需求,以下类型通常会用到:

### Position - 三维位置

**用途**: 表示三维空间中的点坐标

**典型用法**:
```csharp
// 创建位置
Position pos1 = new Position(1000, 2000, 3000);  // Easting, Northing, Elevation
Position pos2 = new Position();  // 原点 (0, 0, 0)

// 访问坐标
double easting = pos1.Easting;
double northing = pos1.Northing;
double elevation = pos1.Elevation;

// 计算距离
double distance = pos1.DistanceTo(pos2);

// 位置运算
Position midPoint = pos1.MidPoint(pos2);
```

---

### Orientation - 方向/姿态

**用途**: 表示三维空间中的方向(通常用旋转矩阵或四元数)

**典型用法**:
```csharp
// 创建方向
Orientation orient1 = new Orientation();  // 默认方向
Orientation orient2 = Orientation.CreateFromEulerAngles(roll, pitch, yaw);

// 旋转向量
Vector3 rotated = orient1.RotateVector(originalVector);

// 组合方向
Orientation combined = orient1 * orient2;
```

---

### Vector - 向量

**用途**: 表示三维向量,用于方向、位移等计算

**典型用法**:
```csharp
// 创建向量
Vector3 v1 = new Vector3(1, 0, 0);  // X轴方向
Vector3 v2 = new Vector3(0, 1, 0);  // Y轴方向

// 向量运算
Vector3 sum = v1 + v2;
Vector3 diff = v1 - v2;
double dotProduct = v1.Dot(v2);
Vector3 crossProduct = v1.Cross(v2);

// 归一化
Vector3 normalized = v1.Normalize();

// 长度
double length = v1.Length();
```

---

## 常见操作示例

### 1. 计算两点之间的距离和方向

```csharp
using Aveva.Pdms.Maths.Geometry;

public void CalculateDistanceAndDirection(Position pos1, Position pos2)
{
    // 计算距离
    double dx = pos2.Easting - pos1.Easting;
    double dy = pos2.Northing - pos1.Northing;
    double dz = pos2.Elevation - pos1.Elevation;

    double distance = Math.Sqrt(dx * dx + dy * dy + dz * dz);

    Console.WriteLine($"距离: {distance:F2} mm");

    // 计算方向角(水平面)
    D2Angle horizontalAngle = D2Angle.CreateRadians(Math.Atan2(dy, dx));
    Console.WriteLine($"水平角度: {horizontalAngle.Degrees():F2}°");

    // 计算垂直角
    double horizontalDist = Math.Sqrt(dx * dx + dy * dy);
    D2Angle verticalAngle = D2Angle.CreateRadians(Math.Atan2(dz, horizontalDist));
    Console.WriteLine($"垂直角度: {verticalAngle.Degrees():F2}°");
}

// 使用
Position pos1 = new Position(0, 0, 0);
Position pos2 = new Position(1000, 2000, 500);
CalculateDistanceAndDirection(pos1, pos2);
```

---

### 2. 计算管道的弯曲角度

```csharp
public D2Angle CalculateBendAngle(Position startPoint, Position bendPoint, Position endPoint)
{
    // 计算两个向量
    double dx1 = bendPoint.Easting - startPoint.Easting;
    double dy1 = bendPoint.Northing - startPoint.Northing;
    double dz1 = bendPoint.Elevation - startPoint.Elevation;

    double dx2 = endPoint.Easting - bendPoint.Easting;
    double dy2 = endPoint.Northing - bendPoint.Northing;
    double dz2 = endPoint.Elevation - bendPoint.Elevation;

    // 计算点积
    double dotProduct = dx1 * dx2 + dy1 * dy2 + dz1 * dz2;

    // 计算向量长度
    double len1 = Math.Sqrt(dx1 * dx1 + dy1 * dy1 + dz1 * dz1);
    double len2 = Math.Sqrt(dx2 * dx2 + dy2 * dy2 + dz2 * dz2);

    // 计算夹角(弧度)
    double cosAngle = dotProduct / (len1 * len2);

    // 限制范围避免数值误差
    cosAngle = Math.Max(-1.0, Math.Min(1.0, cosAngle));

    double angleRadians = Math.Acos(cosAngle);

    // 转换为 D2Angle
    D2Angle bendAngle = D2Angle.CreateRadians(angleRadians);

    return bendAngle;
}

// 使用
Position p1 = new Position(0, 0, 0);
Position p2 = new Position(1000, 0, 0);
Position p3 = new Position(1000, 1000, 0);

D2Angle angle = CalculateBendAngle(p1, p2, p3);
Console.WriteLine($"弯曲角度: {angle.Degrees():F2}°");  // 应该输出 90°
```

---

### 3. 计算圆弧上的点

```csharp
public Position GetPointOnArc(Position centre, double radius, D2Angle angle)
{
    // 将角度转换为弧度
    double radians = angle.Radians();

    // 计算圆弧上的点
    double x = centre.Easting + radius * Math.Cos(radians);
    double y = centre.Northing + radius * Math.Sin(radians);
    double z = centre.Elevation;  // 假设在 XY 平面

    return new Position(x, y, z);
}

// 使用
Position centre = new Position(0, 0, 0);
double radius = 1000;

for (int deg = 0; deg <= 360; deg += 45)
{
    D2Angle angle = D2Angle.CreateDegrees(deg);
    Position point = GetPointOnArc(centre, radius, angle);
    Console.WriteLine($"{deg}°: ({point.Easting:F2}, {point.Northing:F2})");
}
```

---

### 4. 坐标变换(局部坐标系到全局坐标系)

```csharp
public Position LocalToGlobal(Position localPos, Position origin, Orientation orient)
{
    // 将局部坐标旋转到全局方向
    Vector3 localVector = new Vector3(localPos.Easting, localPos.Northing, localPos.Elevation);
    Vector3 globalVector = orient.RotateVector(localVector);

    // 平移到全局位置
    Position globalPos = new Position(
        origin.Easting + globalVector.X,
        origin.Northing + globalVector.Y,
        origin.Elevation + globalVector.Z
    );

    return globalPos;
}

// 使用
Position localOrigin = new Position(1000, 2000, 3000);
Orientation orientation = GetCurrentOrientation();
Position localPoint = new Position(100, 0, 0);  // 局部坐标系中X轴100mm处

Position globalPoint = LocalToGlobal(localPoint, localOrigin, orientation);
Console.WriteLine($"全局坐标: ({globalPoint.Easting}, {globalPoint.Northing}, {globalPoint.Elevation})");
```

---

### 5. 计算两条直线的交点(二维)

```csharp
public D2Position? FindIntersection2D(
    D2Position line1Start, D2Position line1End,
    D2Position line2Start, D2Position line2End)
{
    // 计算方向向量
    double dx1 = line1End.X - line1Start.X;
    double dy1 = line1End.Y - line1Start.Y;
    double dx2 = line2End.X - line2Start.X;
    double dy2 = line2End.Y - line2Start.Y;

    // 计算行列式
    double det = dx1 * dy2 - dy1 * dx2;

    // 平行线无交点
    if (Math.Abs(det) < 1e-10)
    {
        return null;
    }

    // 计算交点参数
    double t = ((line2Start.X - line1Start.X) * dy2 - (line2Start.Y - line1Start.Y) * dx2) / det;

    // 计算交点
    double intersectX = line1Start.X + t * dx1;
    double intersectY = line1Start.Y + t * dy1;

    return new D2Position(intersectX, intersectY);
}

// 使用
D2Position p1 = new D2Position(0, 0);
D2Position p2 = new D2Position(100, 100);
D2Position p3 = new D2Position(0, 100);
D2Position p4 = new D2Position(100, 0);

D2Position? intersection = FindIntersection2D(p1, p2, p3, p4);

if (intersection.HasValue)
{
    Console.WriteLine($"交点: ({intersection.Value.X:F2}, {intersection.Value.Y:F2})");
}
else
{
    Console.WriteLine("两直线平行,无交点");
}
```

---

### 6. 计算点到直线的距离

```csharp
public double PointToLineDistance(Position point, Position lineStart, Position lineEnd)
{
    // 计算方向向量
    double dx = lineEnd.Easting - lineStart.Easting;
    double dy = lineEnd.Northing - lineStart.Northing;
    double dz = lineEnd.Elevation - lineStart.Elevation;

    // 计算线段长度的平方
    double lengthSquared = dx * dx + dy * dy + dz * dz;

    if (lengthSquared < 1e-10)
    {
        // 线段退化为点
        return point.DistanceTo(lineStart);
    }

    // 计算投影参数 t
    double t = ((point.Easting - lineStart.Easting) * dx +
                (point.Northing - lineStart.Northing) * dy +
                (point.Elevation - lineStart.Elevation) * dz) / lengthSquared;

    // 限制 t 在 [0, 1] 范围内(线段而非直线)
    t = Math.Max(0, Math.Min(1, t));

    // 计算投影点
    Position projection = new Position(
        lineStart.Easting + t * dx,
        lineStart.Northing + t * dy,
        lineStart.Elevation + t * dz
    );

    // 返回距离
    return point.DistanceTo(projection);
}

// 使用
Position point = new Position(50, 100, 0);
Position lineStart = new Position(0, 0, 0);
Position lineEnd = new Position(100, 0, 0);

double distance = PointToLineDistance(point, lineStart, lineEnd);
Console.WriteLine($"点到直线的距离: {distance:F2} mm");  // 应该输出 100
```

---

### 7. 使用 D2Angle 进行精确的角度计算

```csharp
public void DemonstrateD2AnglePrecision()
{
    // 普通计算的精度问题
    double normalSin90 = Math.Sin(Math.PI / 2);
    Console.WriteLine($"Math.Sin(π/2) = {normalSin90}");  // 可能不是精确的 1.0

    // 使用 D2Angle 的精确计算
    D2Angle angle90 = D2Angle.CreateDegrees(90);
    double preciseSin90 = angle90.Sin();
    Console.WriteLine($"D2Angle.Sin(90°) = {preciseSin90}");  // 精确的 1.0

    // 测试其他特殊角度
    D2Angle angle0 = D2Angle.CreateDegrees(0);
    D2Angle angle180 = D2Angle.CreateDegrees(180);
    D2Angle angle270 = D2Angle.CreateDegrees(270);

    Console.WriteLine($"Sin(0°) = {angle0.Sin()}");     // 0.0
    Console.WriteLine($"Sin(180°) = {angle180.Sin()}"); // 0.0
    Console.WriteLine($"Sin(270°) = {angle270.Sin()}"); // -1.0

    Console.WriteLine($"Cos(0°) = {angle0.Cos()}");     // 1.0
    Console.WriteLine($"Cos(90°) = {angle90.Cos()}");   // 0.0
    Console.WriteLine($"Cos(180°) = {angle180.Cos()}"); // -1.0
}
```

---

## 最佳实践

### ✅ 推荐做法

1. **使用 D2Angle 进行角度计算**
   ```csharp
   // 好: 使用 D2Angle
   D2Angle angle = D2Angle.CreateDegrees(90);
   double sin = angle.Sin();  // 精确值

   // 避免: 直接使用 Math 函数
   double sin = Math.Sin(Math.PI / 2);  // 可能有精度误差
   ```

2. **注意单位转换**
   ```csharp
   // 明确指定单位
   D2Angle angle1 = D2Angle.CreateDegrees(90);
   D2Angle angle2 = D2Angle.CreateRadians(Math.PI / 2);

   // 需要时转换
   double degrees = angle2.Degrees();
   double radians = angle1.Radians();
   ```

3. **使用容差比较浮点数**
   ```csharp
   const double tolerance = 1e-6;

   if (Math.Abs(value1 - value2) < tolerance)
   {
       // 认为相等
   }
   ```

4. **验证几何计算结果**
   ```csharp
   Position result = CalculateIntersection(...);

   // 验证结果是否合理
   if (double.IsNaN(result.Easting) || double.IsInfinity(result.Easting))
   {
       Log.Error("几何计算结果无效");
       return;
   }
   ```

### ❌ 避免的做法

1. **不要混合使用不同的角度单位**
   ```csharp
   // 坏: 容易混淆
   double angle = 90;  // 这是度还是弧度?

   // 好: 使用 D2Angle
   D2Angle angle = D2Angle.CreateDegrees(90);
   ```

2. **不要忽略边界情况**
   ```csharp
   // 检查除零
   if (length < 1e-10)
   {
       // 处理退化情况
   }
   ```

3. **不要假设二维计算适用于三维**
   ```csharp
   // 二维距离
   double dist2D = Math.Sqrt(dx * dx + dy * dy);

   // 三维距离
   double dist3D = Math.Sqrt(dx * dx + dy * dy + dz * dz);
   ```

---

## 常见问题排查

### 问题 1: 三角函数结果不精确

**原因**: 使用标准 Math 库而非 D2Angle

**解决**:
```csharp
// 使用 D2Angle 获得精确结果
D2Angle angle = D2Angle.CreateDegrees(90);
double sin = angle.Sin();  // 精确的 1.0
```

---

### 问题 2: 角度比较失败

**原因**: 浮点数精度问题

**解决**:
```csharp
// 坏
if (angle1 == angle2)  // 可能失败

// 好
D2Angle diff = angle1 - angle2;
if (Math.Abs(diff.Degrees()) < 0.001)  // 容差比较
{
    // 认为相等
}
```

---

### 问题 3: 坐标变换结果错误

**原因**: 方向矩阵错误或顺序颠倒

**解决**:
1. 验证方向矩阵是否正交
2. 确认变换顺序(先旋转后平移 vs 先平移后旋转)
3. 使用已知点测试变换

---

## 参考文档

使用 `aveva-apidoc-index` Skill 查阅:
- `Aveva.Pdms.Maths.Geometry.D2Angle.html` - 角度类详情
- `Aveva.Pdms.Maths.Geometry.D2Arc.html` - 二维弧线类详情
- 其他几何类文档位于 `chm_extract_geometry/`

## 相关 Skills

- `aveva-apidoc-index`: API 文档检索
- `aveva-pdms-database`: 数据库操作(元素位置)
- `aveva-pdms-design`: 设计模块(设备定位)
- `aveva-pdms-piping`: 管道专业(管道布线)
