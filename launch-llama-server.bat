@echo off
setlocal

rem Default config path relative to this batch file
set "DEFAULT_CONFIG=%~dp0local\dev_config.yaml"

:ask_config
set /p "CONFIG_PATH=Enter path to config file [%DEFAULT_CONFIG%]: "
if "%CONFIG_PATH%"=="" set "CONFIG_PATH=%DEFAULT_CONFIG%"

rem Expand to full absolute path
for %%I in ("%CONFIG_PATH%") do set "CONFIG_FULL=%%~fI"

echo.
echo Running: python -m clip_helper llama-server --config_file_path "%CONFIG_PATH%"
python -m clip_helper --config_file_path "%CONFIG_PATH%" llama-server

echo.
echo Server process finished. Press any key to close this window.
pause

endlocal
exit /B 0
