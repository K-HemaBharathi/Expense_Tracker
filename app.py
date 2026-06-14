import streamlit as st
import pandas as pd
import os

st.title("Expense Tracker")

name = st.text_input("Enter Name")
expense = st.text_input("Expense Name")
amount = st.number_input("Amount", min_value=0.0)

if st.button("Submit"):
    data = pd.DataFrame([[name, expense, amount]],
                        columns=["Name", "Expense", "Amount"])

    if os.path.exists("expenses.csv"):
        data.to_csv("expenses.csv", mode="a", header=False, index=False)
    else:
        data.to_csv("expenses.csv", index=False)

    st.success("Expense Saved Successfully!")

if os.path.exists("expenses.csv"):
    st.subheader("Saved Expenses")
    st.dataframe(pd.read_csv("expenses.csv"))
