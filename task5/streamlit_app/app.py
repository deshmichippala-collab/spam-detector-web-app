"""Spam detector demo (Streamlit). Run: streamlit run app.py
Put model.joblib (from gradio_app/train_and_save.py) next to this file."""
from pathlib import Path

import joblib
import streamlit as st

st.set_page_config(page_title="Spam message detector")
st.title("Spam message detector")
st.caption("A learning project. It can be wrong: do not use it to block real messages without checking.")

MODEL_PATH = Path(__file__).with_name("model.joblib")
if not MODEL_PATH.exists():
    st.error("model.joblib not found: train it first (see README).")
    st.stop()


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


model = load_model()
message = st.text_area("Message", placeholder="Paste a text message here")
if st.button("Check"):
    text = message.strip()
    if not text:
        st.warning("Please type a message first.")
    elif len(text) > 1000:
        st.warning("That message is too long (max 1,000 characters).")
    else:
        label = model.predict([text])[0]
        confidence = max(model.predict_proba([text])[0])
        st.success(f"{label.upper()} ({confidence:.0%} confident)")
