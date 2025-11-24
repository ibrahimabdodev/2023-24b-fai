import streamlit as st
st.title('My First Streamlit App')
st.write('Hello, Streamlit!')
number = st.slider('Pick a number', 0, 100)
st.write('You selected:', number)
 
# Set the title of the web app with green color
st.title("Green Calculator")
 
# Sidebar for additional information or settings (optional)
st.sidebar.write("This is a simple calculator app.")
 
# Get user input for two numbers
num1 = st.number_input("Enter the first number:")
num2 = st.number_input("Enter the second number:")
 
# Select the operation (addition, subtraction, multiplication, division)
operation = st.radio("Select Operation:", ["Addition", "Subtraction", "Multiplication", "Division"])
 
# Perform the selected operation based on user input
result = 0.0
if operation == "Addition":
    result = num1 + num2
elif operation == "Subtraction":
    result = num1 - num2
elif operation == "Multiplication":
    result = num1 * num2
elif operation == "Division":
    if num2 != 0:
        result = num1 / num2
    else:
        st.warning("Cannot divide by zero. Please enter a non-zero value for the second number.")
 
# Display the result with a green color
st.success(f"Result of {operation}: {result}")