@echo off
echo Starting Payout Application Frontend Server...
echo.

cd frontend

echo Starting HTTP server on http://localhost:8000
echo The frontend will be available at: http://localhost:8000
echo Press Ctrl+C to stop the server
echo.
echo Make sure the backend is running on http://localhost:5000
echo.

python -m http.server 8000

pause
