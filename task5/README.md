# Spam Message Detector: Task 5 (Model deployed as a web app)

A small Gradio web app that classifies a text message as **SPAM** or **HAM** (not spam),
using a TF-IDF + Logistic Regression model. It checks the input (empty / too long) and shows a
helpful message instead of an error.

## Screenshots
**1. Working input: spam message detected**

![Working app - spam](screenshots/working_spam.png)

**2. Working input: normal message detected**

![Working app - ham](screenshots/working_ham.png)

**3. Invalid input: an empty message shows a helpful message, not an error**

![Invalid input](screenshots/invalid.png)

## Quick start
**Windows:** double-click `run.bat`  |  **Mac/Linux:** `bash run.sh`

Or manually:
```
cd gradio_app
python -m venv .venv
.venv\Scripts\activate          # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python make_dataset.py          # only if you do NOT have your own sms_messages.csv
python train_and_save.py        # trains and saves model.joblib
python app.py                   # open http://127.0.0.1:7860
```
Streamlit version: copy `model.joblib` into `streamlit_app/`, then
`pip install -r streamlit_app/requirements.txt` and `streamlit run streamlit_app/app.py`.

> **Using your own Task 2 data?** Put your `sms_messages.csv` (columns `label`, `message`;
> labels `ham`/`spam`) in `gradio_app/` and skip `make_dataset.py`. Then update the numbers in
> the model card below from the output of `train_and_save.py`.

---

# Model card: Spam message detector

## Model details
- Type: TF-IDF vectorizer + Logistic Regression (scikit-learn Pipeline)
- Version and date: v1.0, December 2026
- Author: VirtualWorks AI & Machine Learning internship, Task 5 submission

## Intended use
- A learning/demo tool that shows how a spam classifier can be wrapped in a web app. Intended for
  students and reviewers exploring the project.

## Out of scope: where it should NOT be used
- Not for automatically blocking, deleting or reporting real messages without a human check.
- Not for non-English messages, emails, or any high-stakes decision (legal, financial, safety).

## Training data
- VirtualWorks-style practice SMS dataset (`make_dataset.py` generates a synthetic one):
  5,520 messages, about 13% spam. Split 80% train / 20% test (1,104 test messages),
  stratified by label, `random_state=42`.
- If you replace it with your Task 2 data, update this section.

## Evaluation
| Metric (test set) | Value |
|---|---|
| Precision (spam) | 1.000 |
| Recall (spam) | 1.000 |
| F1 (spam) | 1.000 |

These perfect scores come from the **synthetic** practice data, which has very repetitive
wording. They would NOT hold on real-world messages. Re-run `train_and_save.py` with your real
Task 2 data and copy its numbers here.

## Limitations
1. Trained on a small, templated dataset: real spam uses far more varied wording, so accuracy on
   real messages will be lower (the 65% confidence on a short, vague spam example shows this).
2. Bag-of-words model: it ignores context, sarcasm, misspellings it never saw, and non-English text.
3. Spammers adapt, so the model goes stale and needs retraining on fresh data.

## Ethical considerations
- A false positive (a real message marked spam) can make someone miss an OTP, a bank alert or a
  job offer; a false negative can let a scam through. To reduce risk the app shows a confidence
  score, carries a "can be wrong" warning, and the model should only assist a human, never act alone.
- Messages typed into the app are not stored.

## How to run
```
pip install -r gradio_app/requirements.txt
cd gradio_app && python train_and_save.py && python app.py
```
