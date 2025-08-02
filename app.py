import streamlit as st
import joblib

# Load model
model = joblib.load("notebooks/model/imdb_pipeline.pkl")

# App UI
st.set_page_config(page_title="IMDb Review Sentiment", layout="centered")
st.title("🎬 IMDb Movie Review Sentiment Analyzer")

user_input = st.text_area("Enter a movie review:")

if st.button("Analyze"):
    if user_input.strip():
        prediction = model.predict([user_input])[0]
        label = "Positive 😊" if prediction == 1 else "Negative 😞"
        st.subheader("Sentiment:")
        st.success(label)
    else:
        st.warning("Please enter some text.")