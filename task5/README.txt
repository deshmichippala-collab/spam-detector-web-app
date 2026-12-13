Task 5 - Spam detector web app (ready to run)
=============================================
START HERE: open README.md (project page + model card).

Fastest way to run:
  Windows : double-click run.bat
  Mac/Linux: bash run.sh
Then open http://127.0.0.1:7860 in your browser.

Folders:
  gradio_app/      app.py, train_and_save.py, make_dataset.py, sms_messages.csv, requirements.txt
  streamlit_app/   alternative Streamlit app (needs model.joblib copied in)
  screenshots/     working_spam.png, working_ham.png, invalid.png
  docs/            original task templates (model card and screenshot checklist)

model.joblib is NOT included on purpose: it is created by train_and_save.py so it always
matches your installed scikit-learn version.
