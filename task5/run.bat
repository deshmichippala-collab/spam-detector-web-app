@echo off
REM One-command setup + run (Windows). Double-click or run: run.bat
cd gradio_app
python -m venv .venv
call .venv\Scripts\activate
pip install -r requirements.txt
if not exist sms_messages.csv python make_dataset.py
python train_and_save.py
python app.py
