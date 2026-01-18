@echo off
REM Simple launcher script for Neuro-Learning Hub (Windows)

echo 🧠 Launching Neuro-Learning Hub...
echo ==================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if dependencies are installed
python -c "import PyQt6" 2>nul
if errorlevel 1 (
    echo 📦 Installing dependencies...
    pip install -r requirements.txt
)

echo.
echo ✓ Environment ready!
echo 🚀 Starting application...
echo.

REM Launch the application
python main.py

pause
