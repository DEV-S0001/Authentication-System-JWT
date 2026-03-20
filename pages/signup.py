import streamlit as st
from auth_utils import get_user, create_user

st.header("🆕 Sign Up")

col1, col2 = st.columns([1, 2])
with col1:
    username = st.text_input("Username *", help="Unique username")
with col2:
    email = st.text_input("Email *", help="Your email address")

password = st.text_input("Password *", type="password", help="Min 6 characters")

col_btn, _ = st.columns([1, 3])
with col_btn:
    if st.button("✅ Sign Up", type="primary"):
        username = username.strip()
        email = email.strip()

        if not all([username, email, password]):
            st.error("❌ Fill all fields.")
        elif len(password) < 6:
            st.error("❌ Password must be at least 6 characters.")
        elif get_user(username):
            st.error("❌ Username already exists!")
        else:
            try:
                create_user(username, email, password)
                st.success("🎉 Account created! Go to **Login** page.")
            except Exception as e:
                st.error(f"❌ Error: {e}")
