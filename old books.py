import streamlit as st
import pandas as pd
import math


# BACKGROUND (URL)

def set_bg():
    bg_url = "https://images.unsplash.com/photo-1507842217343-583bb7270b66"

    st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("{bg_url}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }}
    .stApp::before {{
        content: "";
        position: fixed;
        inset: 0;
        background: rgba(255,255,255,0.6);
        z-index: 0;
    }}
    .block-container {{
        position: relative;
        z-index: 1;
    }}
    </style>
    """, unsafe_allow_html=True)

# SETUP

st.set_page_config(page_title="Old Books Selling App", layout="centered")
set_bg()

# ---------------------------
# SESSION STATE
# ---------------------------
if "books" not in st.session_state:
    st.session_state.books = []

if "cart" not in st.session_state:
    st.session_state.cart = []

if "wishlist" not in st.session_state:
    st.session_state.wishlist = []

if "role" not in st.session_state:
    st.session_state.role = None

# ---------------------------
# DATA
# ---------------------------
locations = {
    "Hyderabad": (17.3850, 78.4867),
    "Secunderabad": (17.4399, 78.4983),
    "Kukatpally": (17.4948, 78.3996)
}

# ---------------------------
# HOME
# ---------------------------
if st.session_state.role is None:
    st.title("📚 Old Books Selling App")
    col1, col2 = st.columns(2)

    if col1.button("👤 Seller"):
        st.session_state.role = "seller"

    if col2.button("🛒 Buyer"):
        st.session_state.role = "buyer"

    st.stop()

# ===========================
# SELLER
# ===========================
if st.session_state.role == "seller":

    if st.button("⬅ Back"):
        st.session_state.role = None
        st.rerun()

    st.header("Sell Book")

    title = st.text_input("Book Title")
    author = st.text_input("Author")

    category = st.selectbox("Category", ["Academic", "Story", "Comics", "Others"])

    actual = st.number_input("Actual Price", min_value=0)
    selling = st.number_input("Selling Price", min_value=0)

    discount = 0
    if actual > 0 and selling > 0:
        discount = ((actual - selling) / actual) * 100
        st.write(f"Discount: {discount:.2f}%")

    image = st.file_uploader("Upload Image")

    loc = st.selectbox("Location", list(locations.keys()))
    lat, lon = locations[loc]
    st.map(pd.DataFrame({"lat": [lat], "lon": [lon]}))

    phone = st.text_input("Phone")
    msg = st.text_area("Message")

    if st.button("Add Book"):
        st.session_state.books.append({
            "title": title,
            "author": author,
            "category": category,
            "selling": selling,
            "discount": round(discount, 2),
            "image": image,
            "location": loc,
            "phone": phone,
            "chat": msg
        })
        st.success("Book Added!")

# ===========================
# BUYER
# ===========================
elif st.session_state.role == "buyer":

    if st.button("⬅ Back"):
        st.session_state.role = None
        st.rerun()

    st.header("Buy Books")

    search = st.text_input("🔍 Search")
    category = st.selectbox("Category", ["All", "Academic", "Story", "Comics", "Others"])

    for i, book in enumerate(st.session_state.books):

        if category != "All" and book["category"] != category:
            continue

        if search and search.lower() not in book["title"].lower():
            continue

        st.write(f"**{book['title']}** by {book['author']}")
        st.write(f"📂 {book['category']}")
        st.write(f"₹{book['selling']} (Discount {book['discount']}%)")
        st.write(f"📍 {book['location']}")
        st.write(f"📞 {book['phone']}")

        if book["image"]:
            st.image(book["image"], width=150)

        col1, col2, col3 = st.columns(3)

        # Chat
        with col1:
            if st.button("💬 Chat", key=f"chat{i}"):
                st.info(book["chat"])

        # Cart
        with col2:
            if st.button("🛒 Cart", key=f"cart{i}"):
                st.session_state.cart.append(book)

        # Wishlist
        with col3:
            if st.button("❤️ Wishlist", key=f"wish{i}"):
                st.session_state.wishlist.append(book)

    # Cart Section
    st.subheader("🛒 Cart")
    for item in st.session_state.cart:
        st.write(f"{item['title']} - ₹{item['selling']}")

    # Wishlist Section
    st.subheader("❤️ Wishlist")
    for item in st.session_state.wishlist:
        st.write(f"{item['title']} - ₹{item['selling']}")