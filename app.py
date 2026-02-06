"""
Movie Interest Prediction App
"""

import streamlit as st
import pandas as pd
import pickle

# Page configuration
st.set_page_config(
    page_title="Movie Interest Predictor",
    layout="centered"
)

def load_model():
    """Load the trained model"""
    try:
        with open('model.pkl', 'rb') as f:
            model = pickle.load(f)
        return model
    except FileNotFoundError:
        st.error("Model file not found!")
        return None

def main():
    """Main function"""
    
    # Title
    st.title("Movie Interest Predictor")
    
    # Load model
    model = load_model()
    
    if model is None:
        return
    
    # INPUT
    st.header("Input")
    
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("Age", min_value=1, max_value=100, value=25)
    
    with col2:
        gender = st.selectbox("Gender", options=[("Male", 1), ("Female", 0)], format_func=lambda x: x[0])
        gender_value = gender[1]
    
    # PREDICT BUTTON
    if st.button("Predict"):
        
        # Make prediction
        input_df = pd.DataFrame([[age, gender_value]], columns=['Age', 'Gender'])
        prediction = model.predict(input_df)
        predicted_interest = prediction[0]
        
        # OUTPUT
        st.header("Output")
        st.success(f"Predicted Interest: {predicted_interest}")

if __name__ == "__main__":
    main()

