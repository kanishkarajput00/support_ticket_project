import streamlit as st
import joblib
import os

st.set_page_config(page_title="Ticket Priority Predictor", page_icon="🎫")

# Load model & vectorizer
model_path = os.path.join("..", "models", "model.pkl")
vectorizer_path = os.path.join("..", "models", "vectorizer.pkl")

model = joblib.load(model_path)
vectorizer = joblib.load(vectorizer_path)

st.title("🎫 Support Ticket Priority Predictor")
st.write("Enter your support ticket text to predict priority.")

ticket_text = st.text_area("✍️ Ticket Description")

if st.button("Predict Priority"):
    if ticket_text.strip() == "":
        st.warning("Please enter ticket text.")
    else:
        text_vec = vectorizer.transform([ticket_text])
        prediction = model.predict(text_vec)
        st.success(f"✅ Predicted Priority: **{prediction[0]}**")
