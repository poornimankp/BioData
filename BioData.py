import streamlit as st
from PIL import Image

# Title
st.title("Dr. Poornima Mahadevappa")

# Header
st.header("About Me")

# Add Image
image = Image.open("Poorni NBG.png")
st.image(image, caption="My Profile Picture", width=250)

# Facts about yourself
st.text("1. I am a Lecturer at the School of Computer Science.")
st.text("2. I enjoy teaching AI, Machine Learning, and Cybersecurity.")
st.text("3. I love learning new technologies.")

# Success Message
st.success("Welcome to my first Streamlit app!")