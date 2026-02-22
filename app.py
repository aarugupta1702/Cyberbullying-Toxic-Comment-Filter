import streamlit as st
import joblib

model = joblib.load('toxic_model.pkl')
vectorizer = joblib.load('toxic_vectorizer.pkl')

st.title("Cyberbullying & Hate Speech Filter")
user_input = st.text_area("Paste a comment or tweet here:")

if st.button("Check Comment"):
    if user_input:
        transformed_input = vectorizer.transform([user_input])
        prediction = model.predict(transformed_input)
        
        if prediction[0] == 1:
            st.error(" Warning: This comment contains TOXIC or OFFENSIVE language.")
        else:
            st.success(" This comment appears to be SAFE.")
    else:
        st.warning("Please enter a comment to check.")