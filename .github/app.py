import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib
import os
os.makedirs("../models", exist_ok=True)

data = {
    "ticket":[
    
        "Server is down urgently",
        "Password reset required",
        "Website loading very slow",
        "Need help with account login",
        "Application crashed many times",
        "How to change profile picture"
    ],
    "priority": [
        "High",
        "Low",
        "Medium",
        "Low",
        "High",
        "Low"
    ]
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["ticket"])
y = df["priority"]

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "../models/model.pkl")
joblib.dump(vectorizer, "../models/vectorizer.pkl")

print("✅ Model & Vectorizer saved in models folder")
import streamlit as st

st.title("🎯 Support Ticket Classifier")

st.write("Enter your issue:")

user_input = st.text_input("Type your problem")

if user_input:
    st.write("You entered:", user_input)