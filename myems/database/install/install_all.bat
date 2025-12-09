@echo off
chcp 65001
echo 开始安装 MyEMS 数据库...
echo.

echo [1/13] 创建 myems_system_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_system_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_system_db 创建失败
    pause
    exit /b 1
)
echo myems_system_db 创建成功!
echo.

echo [2/13] 创建 myems_user_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_user_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_user_db 创建失败
    pause
    exit /b 1
)
echo myems_user_db 创建成功!
echo.

echo [3/13] 创建 myems_historical_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_historical_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_historical_db 创建失败
    pause
    exit /b 1
)
echo myems_historical_db 创建成功!
echo.

echo [4/13] 创建 myems_energy_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_energy_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_energy_db 创建失败
    pause
    exit /b 1
)
echo myems_energy_db 创建成功!
echo.

echo [5/13] 创建 myems_billing_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_billing_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_billing_db 创建失败
    pause
    exit /b 1
)
echo myems_billing_db 创建成功!
echo.

echo [6/13] 创建 myems_carbon_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_carbon_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_carbon_db 创建失败
    pause
    exit /b 1
)
echo myems_carbon_db 创建成功!
echo.

echo [7/13] 创建 myems_energy_baseline_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_energy_baseline_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_energy_baseline_db 创建失败
    pause
    exit /b 1
)
echo myems_energy_baseline_db 创建成功!
echo.

echo [8/13] 创建 myems_energy_model_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_energy_model_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_energy_model_db 创建失败
    pause
    exit /b 1
)
echo myems_energy_model_db 创建成功!
echo.

echo [9/13] 创建 myems_energy_plan_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_energy_plan_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_energy_plan_db 创建失败
    pause
    exit /b 1
)
echo myems_energy_plan_db 创建成功!
echo.

echo [10/13] 创建 myems_energy_prediction_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_energy_prediction_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_energy_prediction_db 创建失败
    pause
    exit /b 1
)
echo myems_energy_prediction_db 创建成功!
echo.

echo [11/13] 创建 myems_fdd_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_fdd_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_fdd_db 创建失败
    pause
    exit /b 1
)
echo myems_fdd_db 创建成功!
echo.

echo [12/13] 创建 myems_reporting_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_reporting_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_reporting_db 创建失败
    pause
    exit /b 1
)
echo myems_reporting_db 创建成功!
echo.

echo [13/13] 创建 myems_production_db 数据库...
mysql -u root -proot --default-character-set=utf8mb4 < myems_production_db.sql
if %errorlevel% neq 0 (
    echo 错误: myems_production_db 创建失败
    pause
    exit /b 1
)
echo myems_production_db 创建成功!
echo.

echo ======================================
echo 所有数据库安装完成!
echo ======================================
pause
