@echo off
echo ========================================
echo Quickbase MCP Server Setup
echo ========================================
echo.

REM Check Python
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)
python --version

REM Check Node.js
echo Checking Node.js installation...
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js from https://nodejs.org/
    pause
    exit /b 1
)
node --version

REM Check for .env file
echo.
echo Checking for .env file...
if not exist .env (
    echo ERROR: .env file not found!
    echo Please create a .env file in this directory with your Quickbase credentials.
    echo See README.md for details.
    pause
    exit /b 1
)
echo .env file found!

REM Install uv
echo.
echo Installing uv package manager...
pip install uv

REM Create virtual environment
echo.
echo Creating virtual environment...
uv venv

REM Install dependencies
echo.
echo Installing dependencies...
uv add "mcp[cli]"
uv add requests
uv add python-dotenv

REM Install MCP server
echo.
echo Installing MCP server to Claude Desktop...
call .venv\Scripts\activate.bat && uv run mcp install source/main.py

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Close Claude Desktop completely (check Task Manager)
echo 2. Restart Claude Desktop
echo 3. Go to Settings ^> Developer to verify the server is running
echo.
pause