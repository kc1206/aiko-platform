@echo off
echo Setting up Python virtual environment for AIKO Platform...

REM Create virtual environment
python -m venv venv

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Upgrade pip
python -m pip install --upgrade pip

REM Install dependencies
pip install -r backend\requirements.txt

echo Virtual environment setup complete!
echo To activate: venv\Scripts\activate.bat
echo To deactivate: deactivate