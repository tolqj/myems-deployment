@echo off
chcp 65001 >nul
color 0A
cls

echo ========================================================
echo                MyEMS System Launcher
echo                 Energy Management System
echo ========================================================
echo.

:MENU
echo Please select an option:
echo.
echo [1] Start All Services (API + Admin UI + Web UI)
echo [2] Start API Service Only
echo [3] Start Admin UI Only
echo [4] Start Web UI Only
echo [5] Check Service Status
echo [6] Stop All Services
echo [7] View System Info
echo [0] Exit
echo.
echo ========================================================

set /p choice=Enter your choice (0-7): 

if "%choice%"=="1" goto START_ALL
if "%choice%"=="2" goto START_API
if "%choice%"=="3" goto START_ADMIN
if "%choice%"=="4" goto START_WEB
if "%choice%"=="5" goto CHECK_STATUS
if "%choice%"=="6" goto STOP_ALL
if "%choice%"=="7" goto SHOW_INFO
if "%choice%"=="0" goto EXIT
goto MENU

:START_ALL
cls
echo ========================================================
echo Starting All Services...
echo ========================================================
echo.

echo [1/3] Starting API Service (Port 8000)...
start "MyEMS API" cmd /k "cd /d %~dp0myems\myems-api && python run_windows.py"
timeout /t 3 >nul

echo [2/3] Starting Admin UI (Port 8001)...
start "MyEMS Admin UI" cmd /k "cd /d %~dp0myems\myems-admin && http-server -p 8001 -c-1"
timeout /t 2 >nul

echo [3/3] Starting Web UI (Port 3000)...
start "MyEMS Web UI" cmd /k "cd /d %~dp0myems\myems-web && npm start"
timeout /t 2 >nul

echo.
echo ========================================================
echo All services started successfully!
echo ========================================================
echo.
echo Access URLs:
echo   API Service:   http://localhost:8000
echo   Admin UI:      http://localhost:8001
echo   Web UI:        http://localhost:3000
echo.
echo Login Credentials:
echo   Username:      admin
echo   Email:         admin@myems.io
echo   Password:      admin123
echo.
echo Opening Admin UI in browser...
timeout /t 3 >nul
start http://localhost:8001
echo.
pause
goto MENU

:START_API
cls
echo Starting API Service...
cd /d %~dp0myems\myems-api
python run_windows.py
pause
goto MENU

:START_ADMIN
cls
echo Starting Admin UI...
cd /d %~dp0myems\myems-admin
http-server -p 8001 -c-1
pause
goto MENU

:START_WEB
cls
echo Starting Web UI...
cd /d %~dp0myems\myems-web
npm start
pause
goto MENU

:CHECK_STATUS
cls
echo ========================================================
echo Checking Service Status...
echo ========================================================
echo.

echo Checking API Service (Port 8000)...
netstat -ano | findstr :8000 | findstr LISTENING >nul
if %errorlevel%==0 (
    echo [OK] API Service is running
) else (
    echo [X] API Service is NOT running
)

echo.
echo Checking Admin UI (Port 8001)...
netstat -ano | findstr :8001 | findstr LISTENING >nul
if %errorlevel%==0 (
    echo [OK] Admin UI is running
) else (
    echo [X] Admin UI is NOT running
)

echo.
echo Checking Web UI (Port 3000)...
netstat -ano | findstr :3000 | findstr LISTENING >nul
if %errorlevel%==0 (
    echo [OK] Web UI is running
) else (
    echo [X] Web UI is NOT running
)

echo.
echo Checking MySQL (Port 3306)...
netstat -ano | findstr :3306 | findstr LISTENING >nul
if %errorlevel%==0 (
    echo [OK] MySQL is running
) else (
    echo [X] MySQL is NOT running
)

echo.
echo ========================================================
pause
goto MENU

:STOP_ALL
cls
echo ========================================================
echo Stopping All Services...
echo ========================================================
echo.

echo Stopping processes on port 8000 (API)...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8000 ^| findstr LISTENING') do taskkill /PID %%a /F >nul 2>&1

echo Stopping processes on port 8001 (Admin UI)...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8001 ^| findstr LISTENING') do taskkill /PID %%a /F >nul 2>&1

echo Stopping processes on port 3000 (Web UI)...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :3000 ^| findstr LISTENING') do taskkill /PID %%a /F >nul 2>&1

echo.
echo All services stopped!
echo.
pause
goto MENU

:SHOW_INFO
cls
echo ========================================================
echo              MyEMS System Information
echo ========================================================
echo.
echo System Components:
echo   - API Service:     Python/Falcon REST API
echo   - Admin UI:        AngularJS Management Interface
echo   - Web UI:          React User Dashboard
echo   - Database:        MySQL 8.x (13 databases)
echo.
echo Service Ports:
echo   - API:             8000
echo   - Admin UI:        8001
echo   - Web UI:          3000
echo   - MySQL:           3306
echo.
echo Access URLs:
echo   - API:             http://localhost:8000
echo   - Admin UI:        http://localhost:8001
echo   - Web UI:          http://localhost:3000
echo.
echo Default Credentials:
echo   - Username:        admin
echo   - Email:           admin@myems.io
echo   - Password:        admin123
echo.
echo Database Info:
echo   - Host:            127.0.0.1
echo   - Port:            3306
echo   - User:            root
echo   - Password:        root
echo.
echo Data Statistics:
echo   - Spaces:          5 (Building + 3 Floors + Room)
echo   - Meters:          5 (3 Electric + 2 Water)
echo   - Equipment:       3 (2 HVAC + 1 Production)
echo   - Tenants:         2
echo   - Stores:          2
echo   - History Data:    30 days (hourly records)
echo.
echo ========================================================
pause
goto MENU

:EXIT
cls
echo.
echo Thank you for using MyEMS!
echo.
timeout /t 2 >nul
exit

