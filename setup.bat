@echo off
echo Setting up Multi-Agent System Environment...

if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing dependencies...
pip install -r ai_system\requirements.txt

echo.
echo Setup complete! To run the system:
echo 1. call venv\Scripts\activate
echo 2. python main.py
echo.
pause
