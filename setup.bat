@echo off
setlocal
where py >nul 2>nul
if errorlevel 1 (
  echo Python launcher was not found. Install Python 3.14 and enable the launcher.
  pause
  exit /b 1
)
py -3.14 -m pip install --upgrade pip
if errorlevel 1 goto error
py -3.14 -m pip install -r requirements.txt
if errorlevel 1 goto error
py -3.14 manage.py migrate
if errorlevel 1 goto error
echo.
echo Setup complete. Run run.bat to start SANADGPT.
echo Use py -3.14 manage.py createsuperuser to create your admin account.
pause
exit /b 0
:error
echo Setup failed. Read the error above, then try again.
pause
exit /b 1
