@echo off

REM StayGenie-AI Start Script for Windows

echo 🚀 Starting StayGenie-AI...
echo ================================

REM Check if virtual environment exists
if not exist "venv" (
    echo ⚠️  Virtual environment not found. Creating one...
    python -m venv venv
    echo ✅ Virtual environment created
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if requirements are installed
python -c "import flask" 2>nul
if errorlevel 1 (
    echo 📦 Installing dependencies...
    pip install -r requirements.txt
    echo ✅ Dependencies installed
)

REM Check for OpenAI API key
if "%OPENAI_API_KEY%"=="" (
    echo.
    echo ⚠️  WARNING: OPENAI_API_KEY not set!
    echo Please set your OpenAI API key:
    echo   set OPENAI_API_KEY=your-key-here
    echo.
    echo Or create a .env file with:
    echo   OPENAI_API_KEY=your-key-here
    echo.
    pause
)

REM Start the application
echo.
echo 🌐 Starting Flask server...
echo ================================
echo 📍 Open your browser to: http://localhost:5001
echo ================================
echo.

cd backend
python app.py
