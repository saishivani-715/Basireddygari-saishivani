import streamlit as st
st.set_page_config(page_title="Placement App",page_icon=":tada:")

st.title("Welcome to the Placement App! :tada:")
st.write("Fill the details below to participate in the placement drive.")
st.header("MALLREDDY ENGIMEERING COLLEGE FOR WOMEN")
st.text("WELCOME TO PLACEMENT DRIVE")
# Store name in session state
name = st.text_input("Enter your name", key="name")

# Use session state for button
if st.button("Submit"):
    st.session_state.submitted = True

# Check if submitted
if "submitted" in st.session_state and st.session_state.submitted:

    st.write("Welcome", name)

year = st.selectbox("Select your year:", ["1st","2nd","3rd","4th"])
st.write("year:", year)

branch = st.selectbox("Select your branch:", ["CSE","ECE","MECH","CIVIL"])
    st.write("Branch:", branch)
