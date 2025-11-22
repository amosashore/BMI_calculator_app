import streamlit as st
from PIL import Image
import pandas as pd
import numpy as np

#Display the title
st.markdown("<h1 style='text-align: center;'>AMOS BMI Calculator App</h1>", unsafe_allow_html=True)

#Load and display the image
import os
image_path = os.path.join(os.path.dirname(__file__), 'BMI_Image.jpg')
image = Image.open(image_path)
st.image(image, caption='AMOS BMI Calculation', width='stretch')

#Input fields for weight and height
name = st.text_input("Enter your name:")
height = st.number_input("Enter your height (in meters):", min_value=0.0, max_value=3.0, format="%.2f")
weight = st.number_input("Enter your weight (in kgs):", min_value=0.0, max_value=500.0, format="%.2f")

#Button and Logic to calculate BMI
if st.button("Calculate BMI"):
    if height > 0:
        bmi=weight/(height ** 2)
            
        #Calculate the BMI
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 24.9:
            category = "Normal weight"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

        st.success(f"{name}, your BMI is {bmi:.2f}, which is considered '{category}'.")
    else:
        st.info("Please enter your correct details and click on 'Calculate BMI' to see your results.")

#Display BMI Range Chart
data = pd.DataFrame({
    'BMI Range' : ['Underweight', 'Normal weight', 'Overweight', 'Obese'],
    'Min BMI' : [0, 18.5, 25, 30],
    'Max BMI' : [18.4, 24.9, 29.9, 40]
})

st.bar_chart(data[['Min BMI', 'Max BMI']].set_index(data['BMI Range']))

