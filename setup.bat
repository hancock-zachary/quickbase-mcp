@echo off
echo ========================================
echo Quickbase MCP Server Setup
echo ========================================
echo.

REM Check Python - auto-install via winget if missing (winget ships with Windows 10/11)
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python not found. Installing automatically via winget...
    winget install --id Python.Python.3.12 --silent --accept-package-agreements --accept-source-agreements
    if %errorlevel% neq 0 (
        echo.
        echo ERROR: Automatic Python install failed.
        echo Please install Python manually from https://www.python.org/downloads/
        echo Make sure to check "Add Python to PATH" during installation, then re-run this script.
        pause
        exit /b 1
    )
    REM Refresh PATH so python is available in this session
    set "PATH=%LOCALAPPDATA%\Programs\Python\Python312;%LOCALAPPDATA%\Programs\Python\Python312\Scripts;%PATH%"
    echo Python installed successfully!
)
python --version

REM Detect and fix .env.txt mistake (Windows hides extensions by default)
if exist ".env.txt" (
    if not exist ".env" (
        echo.
        echo NOTE: Found ".env.txt" - renaming to ".env"...
        rename ".env.txt" ".env"
        echo Done!
    )
)

REM Check for .env file - auto-create from .env.example if missing
echo.
echo Checking for .env file...
if not exist ".env" (
    if exist ".env.example" (
        echo .env file not found. Creating from template...
        copy ".env.example" ".env" >nul
        echo.
        echo ========================================
        echo ACTION REQUIRED: Add Your API Key
        echo ========================================
        echo.
        echo Your .env file has been created with shared settings already filled in.
        echo You only need to update one line:
        echo.
        echo     API_KEY_QUICKBASE=^<replace this with your API key^>
        echo.
        echo To get your API key:
        echo   1. Log in to Quickbase
        echo   2. Go to My Preferences ^> My User Information ^> Manage User Tokens
        echo.
        echo Opening .env in Notepad now. Save and close it when done.
        echo.
        pause
        notepad ".env"
        echo.
        echo Continuing setup...
    ) else (
        echo ERROR: .env file not found and no .env.example template available!
        echo Please create a .env file manually. See README.md for details.
        pause
        exit /b 1
    )
) else (
    echo .env file found!
)

REM Install uv using the official standalone installer (no pip required)
echo.
echo Installing uv package manager...
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
if %errorlevel% neq 0 (
    echo WARNING: uv standalone installer failed. Trying pip fallback...
    pip install uv
)

REM Refresh PATH so uv is available in this session
set "PATH=%USERPROFILE%\.local\bin;%USERPROFILE%\.cargo\bin;%PATH%"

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
call .venv\Scripts\activate.bat && uv run mcp install src/main.py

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
