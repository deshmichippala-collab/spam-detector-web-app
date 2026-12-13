"""Spam detector demo (Gradio). Run: python app.py  then open the local link it prints."""
from pathlib import Path

import gradio as gr
import joblib

MODEL_PATH = Path(__file__).with_name("model.joblib")
if not MODEL_PATH.exists():
    raise SystemExit("model.joblib not found: run python train_and_save.py first.")
model = joblib.load(MODEL_PATH)


def predict(message: str) -> str:
    message = (message or "").strip()
    if not message:
        return "Please type a message first."
    if len(message) > 1000:
        return "That message is too long (max 1,000 characters)."
    label = model.predict([message])[0]
    confidence = max(model.predict_proba([message])[0])
    return f"{label.upper()}  ({confidence:.0%} confident)"


demo = gr.Interface(
    fn=predict,
    inputs=gr.Textbox(lines=4, label="Message", placeholder="Paste a text message here"),
    outputs=gr.Textbox(label="Prediction"),
    title="Spam message detector",
    description="A learning project. It can be wrong: do not use it to block real messages without checking.",
    examples=[["Are we still meeting at the library at 5?"], ["URGENT: your account KYC is pending, update now at http://kyc-update.example/1"], [""]],
)

if __name__ == "__main__":
    demo.launch()
