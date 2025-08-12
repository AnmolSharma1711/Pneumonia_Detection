import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Set custom Streamlit theme using markdown and CSS
st.markdown(
    """
    <style>
    /* Background with subtle Indian motif */
    .stApp {
        background: linear-gradient(135deg, #fbeee6 0%, #f5e1da 100%);
        font-family: 'Merriweather', serif;
    }
    /* Title styling */
    .main h1 {
        color: #8d5524;
        font-family: 'Merriweather', serif;
        text-shadow: 1px 1px 2px #e1b382;
    }
    /* Card style for uploader and results */
    .block-container {
        background: #fff8f0;
        border-radius: 18px;
        box-shadow: 0 4px 24px 0 rgba(141,85,36,0.08);
        padding: 2rem 2rem 2rem 2rem;
        border: 2px solid #e1b382;
    }
    /* Button styling */
    .stButton>button {
        background-color: #e1b382;
        color: #8d5524;
        border-radius: 8px;
        border: none;
        font-size: 1.1rem;
        font-family: 'Merriweather', serif;
        font-weight: bold;
        padding: 0.5rem 1.5rem;
        box-shadow: 0 2px 8px 0 rgba(141,85,36,0.10);
    }
    .stButton>button:hover {
        background-color: #8d5524;
        color: #fff8f0;
    }
    /* Prediction label */
    .prediction-label {
        font-size: 1.5rem;
        color: #b05d1e;
        font-weight: bold;
        margin-top: 1rem;
        font-family: 'Merriweather', serif;
    }
    /* Confidence */
    .confidence-label {
        font-size: 1.1rem;
        color: #4e342e;
        margin-bottom: 1rem;
    }
    /* Image border */
    img {
        border: 3px solid #e1b382;
        border-radius: 12px;
        margin-bottom: 1rem;
    }
    </style>
    <link href="https://fonts.googleapis.com/css2?family=Merriweather:wght@400;700&display=swap" rel="stylesheet">
    """,
    unsafe_allow_html=True
)

# Add a classic Indian medical science touch

# Styled header only, no logo
st.markdown(
    """
    <div style='width:100%; display:flex; flex-direction:column; align-items:center; justify-content:center; margin-top:2rem; margin-bottom:1.5rem;'>
        <h2 style='color:#8d5524; font-family:Merriweather,serif; margin:0; padding:0;'>AyurSwasthya</h2>
        <p style='color:#b05d1e; font-size:1.1rem; margin:0; padding:0;'>A Pneumonia Detection Model</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Load model
model = tf.keras.models.load_model("pneumonia_model.h5")


# Remove default title, replaced by custom markdown above
st.write("Upload a chest X-ray image to check for Pneumonia.")


# File uploader with custom label
uploaded_file = st.file_uploader("🩻 Upload a chest X-ray image (JPG/PNG)", type=["jpg", "jpeg", "png"])

# Prediction function
def predict(image):
    img = image.resize((150, 150))  # Resize to match model input
    img_array = np.array(img) / 255.0  # Normalize
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension
    prediction = model.predict(img_array)
    return prediction[0][0]  # Assuming binary classification (0=Normal, 1=Pneumonia)


if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded X-ray", use_container_width=True)
    st.write(":orange[Classifying...]")
    pred = predict(image)
    label = "Pneumonia" if pred > 0.5 else "Normal"
    confidence = pred if pred > 0.5 else 1 - pred
    st.markdown(f"<div class='prediction-label'>Prediction: {label}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='confidence-label'>Confidence: {confidence*100:.2f}%</div>", unsafe_allow_html=True)
    # Consultancy based on prediction and confidence
    if label == "Pneumonia":
        if confidence > 0.85:
            st.error("High confidence of pneumonia detected. Please consult a medical professional immediately.")
        elif confidence > 0.65:
            st.warning("Possible pneumonia detected. It is strongly advised to consult a doctor for further evaluation.")
        else:
            st.info("There are some signs of pneumonia, but the result is not highly confident. Consider consulting a doctor if you have symptoms.")
    else:
        if confidence > 0.85:
            st.success("No pneumonia detected with high confidence. Stay healthy!")
        elif confidence > 0.65:
            st.info("No pneumonia detected, but confidence is moderate. If you have symptoms, consider a checkup.")
        else:
            st.warning("Result is not highly confident. If you have symptoms or concerns, please consult a medical professional.")
    
