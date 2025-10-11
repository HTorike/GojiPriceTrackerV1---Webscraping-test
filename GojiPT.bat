@echo off

set ROOT_DIR="%~dp0"
cd %ROOT_DIR%

call .\venv\Scripts\activate.bat

cd GojiPriceTracker

start /min python RunScraperDjango.py

call deactivate

exit