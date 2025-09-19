import streamlit as st

# Add custom CSS for background color
st.markdown(
    """
    <style>
    body {
        background-color: #e3f2fd;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title(" Student Scholarship Eligibility Checker")
name = st.text_input("Enter Student Name")
marks = st.number_input("Enter Percentage Marks (0-100)", min_value=0, max_value=100, step=1)
income = st.number_input("Enter Annual Family Income (in ₹)", min_value=0)
category = st.selectbox("Select Category", ["General", "OBC", "SC", "ST"])

if st.button("Check Eligibility"):
    if marks >= 85 and income <= 800000:
        st.success(f"{name} is eligible for Merit Scholarship!")
    elif marks >= 70 and category in ["SC", "ST", "OBC"] and income <= 1000000:
        st.success(f"{name} is eligible for Reservation Scholarship!")
    elif marks >= 60 and income <= 500000:
        st.success(f"{name} is eligible for Financial Aid Scholarship!")
    else:
        st.error(f"Sorry {name}, not eligible for any scholarship.")

