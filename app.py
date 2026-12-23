import streamlit as st
import random

st.set_page_config(page_title="Number Guessing Game", page_icon="🎯")

st.title("🎯 Number Guessing Game")
st.write("I picked a number between 1 and 100. Can you guess it?")

# Start a new game
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.won = False

guess = st.number_input("Enter your guess", min_value=1, max_value=100, step=1)

if st.button("Guess"):
    if not st.session_state.won:
        st.session_state.attempts += 1

        if guess < st.session_state.number:
            st.warning("Too low. Try a bigger number.")
        elif guess > st.session_state.number:
            st.warning("Too high. Try a smaller number.")
        else:
            st.session_state.won = True
            st.success(f"Correct. You guessed it in {st.session_state.attempts} attempts.")
            st.balloons()

st.write(f"Attempts: {st.session_state.attempts}")

if st.button("Play Again"):
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.won = False
    st.rerun()
