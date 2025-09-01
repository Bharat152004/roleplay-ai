@echo off
echo Starting AI Language Learning Roleplay Application...
echo.

REM Check if .env file exists
if not exist .env (
    echo ❌ .env file not found!
    echo Please copy .env.example to .env and add your Gemini API key
    echo Get your API key from: https://makersuite.google.com/app/apikey
    pause
    exit /b 1
)

REM Activate virtual environment and start Streamlit
echo 🚀 Starting Streamlit application...
C:\roleplay\.venv\Scripts\python.exe -m streamlit run app.py

pause
