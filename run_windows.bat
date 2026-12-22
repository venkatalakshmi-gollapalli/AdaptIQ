@echo off
cd /d "%~dp0\backend"
if not exist ..\.venv (
  python -m venv ..\.venv
)
call ..\.venv\Scripts\activate
python -m pip install -r requirements.txt
python init_db.py
python app.py
