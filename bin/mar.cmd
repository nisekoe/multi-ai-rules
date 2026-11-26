@echo off
setlocal
set "PYTHONIOENCODING=utf-8"
set "PYTHONUTF8=1"
set "MAR_ROOT=%~dp0.."
set "MAR_PY="
if defined MAR_PYTHON if exist "%MAR_PYTHON%" set "MAR_PY=%MAR_PYTHON%"
if not defined MAR_PY if exist "%MAR_ROOT%\local\python.txt" set /p MAR_PY=<"%MAR_ROOT%\local\python.txt"
if not defined MAR_PY for /f "delims=" %%i in ('where python 2^>nul') do if not defined MAR_PY set "MAR_PY=%%i"
if not defined MAR_PY (
    echo [mar] Python not found. Put python.exe path in %MAR_ROOT%\local\python.txt 1>&2
    exit /b 2
)
"%MAR_PY%" "%MAR_ROOT%\tools\mar.py" %*
exit /b %ERRORLEVEL%
