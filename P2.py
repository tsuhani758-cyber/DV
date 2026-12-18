import streamlit as st
x=st.radio( 'Are you a student',

             options=['Yes','No'])
if x=='Yes':
    st.write('You are a student')
else:
    st.write('Not student')
    st.title('Loan Approval App')
    st.text_input("Name")
    st.number_input("Enter your Salary")