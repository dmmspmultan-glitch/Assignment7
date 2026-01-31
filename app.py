import streamlit as st
import pandas as pd
import numpy as np

# Set page config
st.set_page_config(page_title="First Streamlit Project", page_icon="📊")

# Title
st.title("First Streamlit Project")
st.write("With 6 Basic Components")

# Component 1: Simple Text Input
st.header("Text Input")
name = st.text_input("Enter your name")
if name:
    st.write(f"Hello, {name}! Welcome to Our App")

# Component 2: Number Input & Calculation
st.header("Basic Calculator")
col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("First number", value=10)

with col2:
    num2 = st.number_input("Second number", value=5)

operation = st.selectbox("Operation", ["Add", "Subtract", "Multiply", "Divide"])

if operation == "Add":
    result = num1 + num2
elif operation == "Subtract":
    result = num1 - num2
elif operation == "Multiply":
    result = num1 * num2
else:
    result = num1 / num2 if num2 != 0 else "Cannot divide by zero"

st.write(f"**Result:** {result}")

# Component 3: Simple Data Table
st.header("Data Table")
st.write("Random data table:")

# Create simple data
np.random.seed(42)
data = pd.DataFrame({
    'Student ID': range(1, 11),
    'Math': np.random.randint(50, 100, 10),
    'Science': np.random.randint(50, 100, 10),
    'English': np.random.randint(50, 100, 10)
})

data['Total'] = data['Math'] + data['Science'] + data['English']
data['Average'] = (data['Total'] / 3).round(1)

st.dataframe(data)

# Component 4: Simple Chart
st.header("Simple Chart")
chart_type = st.radio("Choose chart type:", ["Bar Chart", "Line Chart"])

if chart_type == "Bar Chart":
    st.bar_chart(data.set_index('Student ID')[['Math', 'Science', 'English']])
else:
    st.line_chart(data.set_index('Student ID')[['Math', 'Science', 'English']])

# Component 5: Checkbox & Display
st.header("Checkbox Features")
show_stats = st.checkbox("Show Statistics")

if show_stats:
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Highest Math", f"{data['Math'].max()}")
    
    with col2:
        st.metric("Lowest Math", f"{data['Math'].min()}")
    
    with col3:
        st.metric("Average Math", f"{data['Math'].mean():.1f}")

# Component 6: File Upload (Basic)
st.header("Simple File Upload")
uploaded_file = st.file_uploader("Upload a CSV file (optional)", type=['csv'])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        st.write("File uploaded successfully!")
        st.write(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns")
        
        # Show first few rows
        st.write("First 5 rows:")
        st.dataframe(df.head())
        
    except:
        st.error("Error reading file. Please upload a valid CSV file.")
else:
    st.info("No file uploaded. Try our sample data above!")

