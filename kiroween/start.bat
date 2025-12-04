@echo off
echo ========================================
echo   FrankenStory - The Living AI Horror Engine
echo ========================================
echo.

echo Starting Backend Server...
start cmd /k "cd backend && python app.py"

timeout /t 3 /nobreak >nul

echo Starting Frontend Server...
start cmd /k "cd frontend && npm run dev"

echo.
echo ========================================
echo   Both servers are starting!
echo   Backend: http://localhost:5000
echo   Frontend: http://localhost:3000
echo ========================================
echo.
echo Press any key to open the game in your browser...
pause >nul

start http://localhost:3000

echo.
echo Game opened in browser!
echo Close this window when done playing.
echo.
pause
