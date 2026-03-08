import streamlit as st
import random
import string

def generate_password(length, include_numbers, include_special):
    """
    Generates a random password based on the specified length and options.

    :param length: The length of the password
    :param include_numbers: Boolean to include digits
    :param include_special: Boolean to include special characters
    :return: The generated password as a string
    """
    chars = string.ascii_letters
    if include_numbers:
        chars += string.digits
    if include_special:
        chars += string.punctuation
    
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

st.title("Random Password Generator")

st.markdown("Generate strong, random passwords with customizable options.")

length = st.slider("Password Length", min_value=8, max_value=32, value=12, step=1)

include_numbers = st.checkbox("Include Numbers")

include_special = st.checkbox("Include Special Characters")

if st.button("Generate Password"):
    password = generate_password(length, include_numbers, include_special)
    st.text_input("Generated Password", value=password, disabled=True)
    st.success("Password generated successfully!")
