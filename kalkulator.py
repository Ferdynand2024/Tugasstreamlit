import streamlit as st

# Judul aplikasi
st.title("Aplikasi Multifungsi dengan Streamlit oleh Ferdynand")

# Sidebar untuk memilih fitur
menu = st.sidebar.selectbox("Pilih Fitur", ["Kalkulator", "Konversi Suhu", "Deret Fibonacci"])

# -------------------------------
# 1. Kalkulator
# -------------------------------
if menu == "Kalkulator":
    st.subheader("Kalkulator Sederhana")
    
    # Input angka
    num1 = st.number_input("Masukkan angka pertama", value=0.0)
    num2 = st.number_input("Masukkan angka kedua", value=0.0)
    
    # Pilih operator
    operator = st.selectbox("Pilih operator", ["+", "-", "*", "/"])

    if st.button("Hitung"):
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Error: Pembagian dengan nol!"
        st.success(f"Hasil: {result}")

# -------------------------------
# 2. Konversi Suhu
# -------------------------------
elif menu == "Konversi Suhu":
    st.subheader("Konversi Suhu")

    suhu = st.number_input("Masukkan nilai suhu", value=0.0)
    satuan = st.selectbox("Pilih satuan asal", ["Celcius", "Reamur", "Fahrenheit"])
    konversi = st.selectbox("Konversi ke", ["Celcius", "Reamur", "Fahrenheit"])

    if st.button("Konversi"):
        if satuan == "Celcius":
            if konversi == "Reamur":
                result = (4/5) * suhu
            elif konversi == "Fahrenheit":
                result = (9/5) * suhu + 32
            else:
                result = suhu

        elif satuan == "Reamur":
            if konversi == "Celcius":
                result = (5/4) * suhu
            elif konversi == "Fahrenheit":
                result = (9/4) * suhu + 32
            else:
                result = suhu

        elif satuan == "Fahrenheit":
            if konversi == "Celcius":
                result = (5/9) * (suhu - 32)
            elif konversi == "Reamur":
                result = (4/9) * (suhu - 32)
            else:
                result = suhu

        st.success(f"Hasil konversi: {result} {konversi}")

# -------------------------------
# 3. Deret Fibonacci
# -------------------------------
elif menu == "Deret Fibonacci":
    st.subheader("Deret Fibonacci")

    n = st.number_input("Masukkan jumlah bilangan Fibonacci", min_value=1, step=1, value=5)
    
    if st.button("Generate"):
        fib = [0, 1]
        for i in range(2, n):
            fib.append(fib[-1] + fib[-2])
        st.success(f"Deret Fibonacci: {fib[:n]}")
