@echo off
title Kerala Swift - Sovereign Servers
echo ================================
echo  KERALA SWIFT x TAKEDOWN AI
echo  Cleaning up old processes...
echo ================================
taskkill /F /IM python.exe /T >nul 2>&1
timeout /t 2 /nobreak >nul

echo Starting all servers...
start "User Portal (Port 5000)" cmd /k "cd /d C:\HACKIIIIII && python app.py"
timeout /t 2 /nobreak >nul
start "Admin Console (Port 5001)" cmd /k "cd /d C:\HACKIIIIII && python admin_app.py"
timeout /t 2 /nobreak >nul
start "Mobile API (Port 5002)" cmd /k "cd /d C:\HACKIIIIII && python mobile_app.py"

echo.
echo ================================
echo  All systems online!
echo ================================
echo  User Portal:   http://localhost:5000/booking
echo  Admin Console: http://localhost:5001
echo  Mobile API:    http://172.21.0.248:5002
echo ================================
pause
