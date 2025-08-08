@echo off
echo Starting Payout Application Backend Server...
echo.

cd backend

echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Starting Flask server on http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
