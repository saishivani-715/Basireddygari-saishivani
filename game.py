import streamlit as st

st.title("FLAMES Game ❤️")

name1 = st.text_input("Enter first name")
name2 = st.text_input("Enter second name")

if st.button("Get Results"):
    if name1 == "" or name2 == "":
        st.warning("Please enter both names")
    else:
        a = list(name1.lower())
        b = list(name2.lower())

        for i in a.copy():
            if i in b:
                a.remove(i)
                b.remove(i)

        n = len(a + b)
        s = "flames"

        while len(s) != 1:
            i = (n % len(s)) - 1
            if i == -1:
                s = s[:len(s) - 1]
            else:
                s = s[i + 1:] + s[:i]

        d = {
            'f': 'Friends',
            'l': 'Love',
            'a': 'Affection',
            'm': 'Marriage',
            'e': 'Engaged',
            's': 'Sibling'
        }

        st.success(f"Result: {d[s]}")
