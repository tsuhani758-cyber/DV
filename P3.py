
import streamlit as st

st.title("Simple Calculator")

num1 = st.number_input("Enter your First Number")
num2 = st.number_input("Enter your Second Number")

operation = st.selectbox(
    "Select Operation",
    options=["Add", "Subtract", "Multiply", "Divide"]
)

if st.button("Calculate"):

    if operation == "Add":
        result = num1 + num2

    elif operation == "Subtract":
        result = num1 - num2

    elif operation == "Multiply":
        result = num1 * num2

    elif operation == "Divide":
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("Cannot divide by zero!")
            result = None

    if result is not None:
        st.success(f"Result: {result}")