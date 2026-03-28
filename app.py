import streamlit as st

st.title("Hai mrecw")
st.write("Welcome to mrecw")
st.header("This is a header")
st.text("MRECW is the best college")

# Store name in session state
name = st.text_input("Enter your name", key="name")

# Use session state for button
if st.button("Submit"):
    st.session_state.submitted = True

# Check if submitted
if "submitted" in st.session_state and st.session_state.submitted:

    st.write("Welcome", name)

    age = st.number_input("Enter your age:", min_value=1, max_value=100, key="age")
    st.write("Age:", age)

    branch = st.selectbox("Select your branch:", ["CSE","ECE","MECH","CIVIL"])
    st.write("Branch:", branch)

    skills = st.multiselect("Select your skills:", ["Python","Java","C++","Javascript"], key="skills")
    st.write("Skills:", skills)

    gender = st.radio("Gender:", ["Male","Female","Other"])
    st.write("Gender:", gender)

    marks = st.slider("Enter your marks:", 0, 100)
    st.write("Marks:", marks)

    resume = st.file_uploader("Upload your resume:", type=["pdf","docx"])
    
    date = st.date_input("Select your date of birth:", key="date")
    st.write("Date of Birth:", date)

    agree = st.checkbox("I agree to the terms and conditions", key="agree")
    if agree:
        st.write("Thank you for agreeing")

    color = st.color_picker("Pick a color:", key="color")
    st.write("Selected color:", color)

    camera = st.camera_input("Take a picture:")
    if camera:
        st.image(camera)
    else:
        st.write("Please take a picture")

    #dark_mode = False  # or True

#if dark_mode:
 #   print("Dark mode is ON")     

    if st.button("Final Submit"):
        st.success("Form submitted successfully 🎉")

    
    






