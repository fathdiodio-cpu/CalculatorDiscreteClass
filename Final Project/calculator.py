import streamlit as st

# ===============================
#   Simple Calculator
# ===============================

st.set_page_config(page_title="Simple Calculator", page_icon="🧮")

st.title("🧮 Simple Calculator")

# Input angka
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)

# Pilih operasi
operation = st.selectbox(
    "Choose operation",
    ["Addition (+)", "Subtraction (-)", "Multiplication (×)", "Division (÷)"]
)

# Tombol hitung
if st.button("Calculate"):
    if operation == "Addition (+)":
        result = num1 + num2

    elif operation == "Subtraction (-)":
        result = num1 - num2

    elif operation == "Multiplication (×)":
        result = num1 * num2

    elif operation == "Division (÷)":
        if num2 == 0:
            st.error("Error: Division by zero is not allowed!")
            st.stop()
        else:
            result = num1 / num2

    # Tampilkan hasil
    st.success(f"Result: **{result}**")
