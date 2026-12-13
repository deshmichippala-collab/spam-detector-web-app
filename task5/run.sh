#!/usr/bin/env bash
# One-command setup + run (Mac/Linux). Usage: bash run.sh
set -e
cd gradio_app
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
[ -f sms_messages.csv ] || python make_dataset.py
python train_and_save.py
python app.py
