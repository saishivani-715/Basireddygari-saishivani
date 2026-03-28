import streamlit as st
import random

st.title("!!!!GUESS ME GAME")

if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)

if "attempts" not in st.session_state:
    st.session_state.attempts = 0

max_attempts = 5

remaining = max_attempts - st.session_state.attempts
hearts = "❤️" * remaining
st.subheader(f"Attempts Left: {hearts}")

guess = st.number_input("Enter your guess", min_value=1, max_value=100, step=1)

if st.button("Submit Guess"):
    st.session_state.attempts += 1
    if guess < st.session_state.number:
        st.write(" Guess higher")
    elif guess > st.session_state.number:
        st.write("Guess lower")
    else:
        st.success(f"Congratulations! You guessed the number {st.session_state.number} in {st.session_state.attempts} attempts.")

if st.session_state.attempts >= max_attempts and guess != st.session_state.number:
    st.error(f"Game over! You've used all {max_attempts} attempts. The number was {st.session_state.number}")
#elif guess != st.session_state.number:
 #   st.write(f"Attempts remaining: {max_attempts - st.session_state.attempts}")

if st.button("Restart"):
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0