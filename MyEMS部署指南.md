# MyEMS 能源管理系统 - 完整部署指南

> **版本:** v5.11.0  
> **更新日期:** 2025-12-09  
> **适用环境:** Windows 10/11

---

## 📋 目录

1. [环境准备](#1-环境准备)
2. [创建数据库](#2-创建数据库)
3. [配置后端服务](#3-配置后端服务)
4. [配置前端界面](#4-配置前端界面)
5. [添加测试数据](#5-添加测试数据)
6. [启动系统](#6-启动系统)
7. [验证部署](#7-验证部署)
8. [常见问题](#8-常见问题)

---

## 1. 环境准备

### 1.1 必需软件

| 软件 | 版本要求 | 下载地址 | 说明 |
|------|----------|----------|------|
| **MySQL** | 8.0+ | https://dev.mysql.com/downloads/mysql/ | 数据库服务 |
| **Python** | 3.11/3.13 | https://www.python.org/downloads/ | 后端运行环境 |
| **Node.js** | 16.0+ | https://nodejs.org/ | 前端构建工具 |
| **http-server** | 最新版 | `npm install -g http-server` | Admin UI服务器 |

### 1.2 验证安装

```powershell
# 检查MySQL
mysql --version
# 输出: mysql  Ver 8.x.x

# 检查Python
python --version
# 输出: Python 3.11.x 或 3.13.x

# 检查Node.js
node --version
# 输出: v16.x.x 或更高

# 检查npm
npm --version
# 输出: 8.x.x 或更高

# 检查http-server
http-server --version
# 输出: v14.x.x 或更高
```

### 1.3 下载源码

```powershell
# 克隆项目
git clone https://github.com/MyEMS/myems.git
cd myems
```

---

## 2. 创建数据库

### 2.1 启动MySQL服务

```powershell
# 确保MySQL服务正在运行
net start MySQL80
```

### 2.2 创建13个数据库

```powershell
# 进入数据库安装目录
cd myems\database\install

# 执行数据库创建脚本 (按顺序执行)
mysql -u root -p < myems_system_db.sql
mysql -u root -p < myems_energy_db.sql
mysql -u root -p < myems_energy_baseline_db.sql
mysql -u root -p < myems_energy_model_db.sql
mysql -u root -p < myems_energy_plan_db.sql
mysql -u root -p < myems_energy_prediction_db.sql
mysql -u root -p < myems_billing_db.sql
mysql -u root -p < myems_carbon_db.sql
mysql -u root -p < myems_fdd_db.sql
mysql -u root -p < myems_historical_db.sql
mysql -u root -p < myems_production_db.sql
mysql -u root -p < myems_reporting_db.sql
mysql -u root -p < myems_user_db.sql
```

### 2.3 验证数据库创建

```sql
mysql -u root -p -e "SHOW DATABASES LIKE 'myems%';"
```

**预期输出:** 13个数据库

```
+---------------------------+
| Database (myems%)         |
+---------------------------+
| myems_billing_db          |
| myems_carbon_db           |
| myems_energy_baseline_db  |
| myems_energy_db           |
| myems_energy_model_db     |
| myems_energy_plan_db      |
| myems_energy_prediction_db|
| myems_fdd_db              |
| myems_historical_db       |
| myems_production_db       |
| myems_reporting_db        |
| myems_system_db           |
| myems_user_db             |
+---------------------------+
```

---

## 3. 配置后端服务

### 3.1 安装Python依赖

```powershell
cd ..\..\myems-api
pip install -r requirements.txt
```

### 3.2 配置数据库连接

编辑 `myems-api\config.py`:

```python
# 数据库配置 (确保所有13个数据库配置一致)
myems_system_db = {
    'user': 'root',
    'password': 'root',  # 修改为你的MySQL密码
    'host': '127.0.0.1',
    'database': 'myems_system_db',
}

# 其他11个数据库配置相同...
```

### 3.3 测试后端连接

```powershell
python test_database.py
```

**预期输出:** `All database connections are OK!`

---

## 4. 配置前端界面

### 4.1 配置 Admin UI

**修改 API 连接地址:**

编辑 `myems-admin\app\api.js`:

```javascript
function getAPI(){
    return "http://127.0.0.1:8000/";
}
```

### 4.2 配置 Web UI

**安装依赖:**

```powershell
cd ..\myems-web
npm install --legacy-peer-deps
```

**配置 API 地址:**

编辑 `myems-web\src\config.js`:

```javascript
export const APIBaseURL = 'http://127.0.0.1:8000';
```

---

## 5. 添加测试数据

### 5.1 创建管理员账号

```powershell
# 返回项目根目录
cd ..\..

# 创建管理员账号 (用户名:admin 密码:admin123)
mysql -u root -proot myems_user_db -e "
INSERT INTO tbl_users 
  (id, name, uuid, display_name, email, salt, password, 
   is_admin, is_read_only, privilege_id, 
   account_expiration_datetime_utc, password_expiration_datetime_utc, failed_login_count)
VALUES 
  (1, 'admin', UUID(), 'Administrator', 'admin@myems.io', 
   '01e2a8ddd6cf4da5b8c42da57715d8da',
   '6f61c6f8816b46f09f3f9119cf9ea76240ed01e5d4ab78c1dadfa4c35edb60327f1ec74a380797f88795a62b747bc20195f5c4584be97128ef14e0890033e704',
   1, 0, NULL, 
   '2099-12-31 16:00:00', '2099-12-31 16:00:00', 0)
ON DUPLICATE KEY UPDATE name=VALUES(name);
"
```

**管理员账号:**
- 用户名: `admin`
- 密码: `admin123`
- 邮箱: `admin@myems.io`

### 5.2 生成演示数据

```powershell
# 生成基础演示数据 (空间、仪表、基础能耗)
python generate_demo_data.py

# 生成补充数据 (设备、租户、商店)
python generate_additional_data.py
```

**生成的数据包括:**
- 空间: 1栋建筑 + 3层楼 + 5个房间
- 仪表: 3个电表 + 2个水表
- 设备: 3个设备(空调、生产线)
- 租户: 2个租户
- 商店: 2个商店
- 历史数据: 30天 × 24小时 = 720条/仪表

---

## 6. 启动系统

### 方法一: 一键启动 (推荐)

**双击运行:**

```
启动MyEMS.bat
```

选择 `[1] 启动所有服务`

---

### 方法二: 手动启动

#### 6.1 启动 API 服务

**打开终端1:**

```powershell
cd myems\myems-api
python run_windows.py
```

**等待输出:**
```
Serving on http://0.0.0.0:8000
```

#### 6.2 启动 Admin UI

**打开终端2:**

```powershell
cd myems\myems-admin
http-server -p 8001 -c-1
```

**等待输出:**
```
Available on:
  http://127.0.0.1:8001
```

#### 6.3 启动 Web UI

**打开终端3:**

```powershell
cd myems\myems-web
npm start
```

**等待输出:**
```
Compiled successfully!
You can now view myems in the browser.
  http://localhost:3000
```

---

## 7. 验证部署

### 7.1 检查服务状态

```powershell
# 检查端口占用
netstat -ano | findstr "8000 8001 3000"
```

**预期输出:**
```
TCP    0.0.0.0:8000     0.0.0.0:0    LISTENING    <PID>
TCP    0.0.0.0:8001     0.0.0.0:0    LISTENING    <PID>
TCP    0.0.0.0:3000     0.0.0.0:0    LISTENING    <PID>
```

### 7.2 测试 API 服务

```powershell
curl http://127.0.0.1:8000/version
```

**预期输出:**
```json
{"version": "MyEMS v5.11.0", "release-date": "2025-11-30", "licensed-to": "COMMUNITY"}
```

### 7.3 登录测试

#### Admin UI (管理后台)

1. 浏览器访问: http://localhost:8001
2. 输入用户名: `admin`
3. 输入密码: `admin123`
4. 输入验证码
5. 点击登录

**功能验证:**
- ✅ 查看 Spaces (空间管理)
- ✅ 查看 Meters (仪表配置)
- ✅ 查看 Equipment (设备管理)

#### Web UI (数据展示)

1. 浏览器访问: http://localhost:3000
2. 输入用户名: `admin` (或邮箱: `admin@myems.io`)
3. 输入密码: `admin123`
4. 输入验证码
5. 点击登录

**功能验证:**
- ✅ 查看 Dashboard (仪表板)
- ✅ 查看 Space Energy (空间能耗)
- ✅ 查看 Equipment Energy (设备能耗)
- ✅ 查看 Tenant Energy (租户能耗)

---

## 8. 常见问题

### 8.1 API 服务启动失败

**错误:** `Address already in use`

**原因:** 端口8000已被占用

**解决:**
```powershell
# 查找占用进程
netstat -ano | findstr :8000

# 结束进程 (替换<PID>为实际进程ID)
taskkill /PID <PID> /F
```

### 8.2 数据库连接失败

**错误:** `Access denied for user 'root'@'localhost'`

**原因:** 数据库密码错误

**解决:**
1. 修改 `myems-api/config.py` 中的数据库密码
2. 确保MySQL服务正在运行: `net start MySQL80`

### 8.3 Admin UI 显示文件列表

**原因:** http-server工作目录错误

**解决:**
```powershell
# 确保在正确目录启动
cd myems\myems-admin
http-server -p 8001 -c-1
```

### 8.4 登录提示 404 Not Found

**原因:** API服务未启动或配置错误

**解决:**
1. 检查API服务: `curl http://127.0.0.1:8000/version`
2. 检查前端API配置:
   - Admin UI: `myems-admin/app/api.js`
   - Web UI: `myems-web/src/config.js`

### 8.5 登录提示用户不存在

**原因:** 管理员账号未创建或密码错误

**解决:**
```powershell
# 重置管理员密码
mysql -u root -proot myems_user_db -e "
UPDATE tbl_users SET 
  salt='01e2a8ddd6cf4da5b8c42da57715d8da',
  password='6f61c6f8816b46f09f3f9119cf9ea76240ed01e5d4ab78c1dadfa4c35edb60327f1ec74a380797f88795a62b747bc20195f5c4584be97128ef14e0890033e704',
  failed_login_count=0 
WHERE name='admin';
"
```

### 8.6 账号被锁定

**错误:** `User account has been locked`

**原因:** 登录失败次数过多

**解决:**
```powershell
mysql -u root -proot myems_user_db -e "UPDATE tbl_users SET failed_login_count=0 WHERE name='admin';"
```

### 8.7 Web UI 编译失败

**错误:** `ERESOLVE unable to resolve dependency tree`

**解决:**
```powershell
cd myems\myems-web
npm install --legacy-peer-deps
```

### 8.8 前端修改后未生效

**原因:** 浏览器缓存

**解决:**
1. 清除浏览器缓存 (Ctrl+Shift+Delete)
2. 确保http-server使用 `-c-1` 参数
3. 使用无痕模式 (Ctrl+Shift+N)

---

## 9. 系统信息

### 9.1 服务端口

| 服务 | 端口 | 协议 | 说明 |
|------|------|------|------|
| MySQL | 3306 | TCP | 数据库服务 |
| API | 8000 | HTTP | REST API |
| Admin UI | 8001 | HTTP | 管理界面 |
| Web UI | 3000 | HTTP | 用户界面 |

### 9.2 默认账号

| 系统 | 用户名 | 密码 | 邮箱 |
|------|----------|--------|------|
| MySQL | root | root | - |
| Admin UI | admin | admin123 | - |
| Web UI | admin | admin123 | admin@myems.io |

### 9.3 目录结构

```
myems/
├── database/          # 数据库SQL脚本
│   └── install/      # 安装脚本 (13个数据库)
├── myems-api/         # 后端API服务 (Python/Falcon)
├── myems-admin/       # 管理后台 (AngularJS)
├── myems-web/         # 用户前端 (React)
├── myems-aggregation/ # 数据汇总服务
├── myems-cleaning/    # 数据清洗服务
├── myems-normalization/ # 数据规范化服务
└── myems-modbus-tcp/  # Modbus数据采集
```

### 9.4 数据统计

**测试数据包含:**
- 空间: 1栋建筑 + 3层楼 + 5个房间 = 9个空间
- 仪表: 5个 (3个电表 + 2个水表)
- 设备: 3个 (2个空调 + 1个生产线)
- 租户: 2个
- 商店: 2个
- 历史数据: 10,800条 (30天 × 24小时 × 15个实体)

---

## 10. 下步操作

### 10.1 探索系统功能

**Admin UI 主要功能:**
- 空间管理 (Space Management)
- 仪表配置 (Meter Configuration)
- 设备管理 (Equipment Management)
- 数据源配置 (Data Source)
- 用户管理 (User Management)
- 租户管理 (Tenant Management)
- 商店管理 (Store Management)

**Web UI 主要功能:**
- 仪表板 (Dashboard)
- 空间能耗 (Space Energy)
- 设备能耗 (Equipment Energy)
- 租户能耗 (Tenant Energy)
- 商店能耗 (Store Energy)
- 能源报表 (Energy Reports)
- 碳排放分析 (Carbon Analysis)

### 10.2 添加真实数据

1. 配置数据采集服务 (myems-modbus-tcp)
2. 配置数据清洗服务 (myems-cleaning)
3. 配置数据规范化服务 (myems-normalization)
4. 配置数据汇总服务 (myems-aggregation)

### 10.3 生产环境部署

1. 使用Nginx代替 http-server
2. 配置 HTTPS 证书
3. 修改默认密码
4. 配置防火墙
5. 设置数据备份

---

## 📞 支持信息

- **项目主页:** https://myems.io
- **GitHub:** https://github.com/MyEMS/myems
- **文档:** https://myems.readthedocs.io
- **当前版本:** v5.11.0

---

## 🎉 快速回顾

**5步完成部署:**

```powershell
# 1. 创建数据库
cd myems\database\install
mysql -u root -p < myems_system_db.sql
# ... (执行所有13个SQL文件)

# 2. 配置后端
cd ..\..\myems-api
pip install -r requirements.txt

# 3. 配置前端
cd ..\myems-web
npm install --legacy-peer-deps

# 4. 生成测试数据
cd ..
python generate_demo_data.py
python generate_additional_data.py

# 5. 启动系统
双击: 启动MyEMS.bat
```

**登录信息:**
- Admin UI: http://localhost:8001 (admin / admin123)
- Web UI: http://localhost:3000 (admin / admin123)

**祝使用顺利!** 🚀
