import streamlit as st

st.title("Expense Tracker")

name = st.text_input("Enter Name")
expense = st.text_input("Expense Name")
amount = st.number_input("Amount", min_value=0.0)

if st.button("Submit"):
    st.success("Expense Added Successfully!")
    st.write("Name:", name)
    st.write("Expense:", expense)
    st.write("Amount:", amount)
