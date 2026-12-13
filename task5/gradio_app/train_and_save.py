"""Train the spam model on sms_messages.csv and save it as model.joblib (used by app.py)."""
import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.read_csv("sms_messages.csv")
X_train, X_test, y_train, y_test = train_test_split(df["message"], df["label"], test_size=0.2, stratify=df["label"], random_state=42)

# The pipeline keeps the vectorizer and the model together, so the app gets both in one file.
model = make_pipeline(TfidfVectorizer(lowercase=True), LogisticRegression(max_iter=2000))
model.fit(X_train, y_train)
print(classification_report(y_test, model.predict(X_test), digits=3))

joblib.dump(model, "model.joblib")
print("saved model.joblib")
