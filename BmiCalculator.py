import streamlit as st
import pandas as pd
import altair as alt

# Configure the Streamlit page
st.set_page_config(page_title="BMI Calculator", page_icon="💪")
st.title("💪 BMI Calculator")
st.write("This application calculates your Body Mass Index (BMI).")

st.header("Enter your details")

# Input fields for height and weight
col1, col2 = st.columns(2)
with col1:
    height = st.number_input("Enter your height in cm", min_value=50, max_value=250, value=170)
with col2:
    weight = st.number_input("Enter your weight in kg", min_value=10, max_value=300, value=70)

st.divider()

# The calculation and display logic runs when the button is pressed
if st.button("Calculate BMI", type="primary"):
    # 1. Calculate BMI
    h_m = height / 100  # Convert height from cm to meters
    bmi = weight / (h_m ** 2)

    # 2. Determine Category and Color based on standard WHO ranges
    if bmi < 18.5:
        category = "Underweight"
        color = "#4D77FF"  # Blue
    elif 18.5 <= bmi < 25.0:
        category = "Normal Weight"
        color = "#00CC66"  # Green
    elif 25.0 <= bmi < 30.0:
        category = "Overweight"
        color = "#FF9933"  # Orange
    else:  # bmi >= 30.0
        category = "Obesity"
        color = "#FF3333"  # Red

    # 3. Display Results
    st.success(f"Your calculated BMI is: **{bmi:.2f}**")

    # Display the category using Markdown with HTML/CSS for the colored box
    st.markdown(
        f"""
        <div style='background-color:{color}; padding: 15px; border-radius: 10px; text-align:center; color: white; margin-bottom: 20px;'>
            <h3 style='margin: 0;'>Category: {category}</h3>
        </div>
        """,
        unsafe_allow_html=True
    )

st.header("📊 BMI Reference Chart")

# Data for the chart
bmi_data = pd.DataFrame({
    "Category": ["Underweight", "Normal", "Overweight", "Obese"],
    "Upper Limit": [18.5, 24.9, 29.9, 40] 
})

# Define custom colors for the chart to match the UI
color_scale = alt.Scale(
    domain=["Underweight", "Normal", "Overweight", "Obese"],
    range=["#4D77FF", "#00CC66", "#FF9933", "#FF3333"]
)

# Create the Altair chart
chart = (
    alt.Chart(bmi_data)
    .mark_bar()
    .encode(
        # Explicitly sort the X-axis to ensure logical order (not alphabetical)
        x=alt.X("Category:N", sort=["Underweight", "Normal", "Overweight", "Obese"], title="BMI Category"),
        y=alt.Y("Upper Limit:Q", title="BMI Upper Limit"),
        color=alt.Color("Category:N", scale=color_scale, legend=None),
        tooltip=["Category", "Upper Limit"]
    )
    .properties(height=400)
)

st.altair_chart(chart, use_container_width=True)