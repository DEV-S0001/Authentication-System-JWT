import streamlit as st
from auth_utils import get_user, verify_password, create_jwt

st.header("🔑 Login")

col1, col2 = st.columns(2)
with col1:
    login_username = st.text_input("Username", key="login_user")
with col2:
    login_password = st.text_input("Password", type="password", key="login_pass")

if st.button("🔐 Sign In", type="primary", use_container_width=True):
    login_username = login_username.strip()
    login_password = login_password.strip()

    if not login_username or not login_password:
        st.warning("Enter username & password")
    else:
        with st.spinner("🔍 Verifying credentials..."):
            user = get_user(login_username)

            # Debug info (optional)
            st.info(f"🔍 Debug: User found = {'Yes' if user else 'No'}")

            if user and verify_password(login_password, user["hashed_password"]):
                token = create_jwt(login_username)
                st.session_state.token = token
                st.success("🎊 Login successful! Token stored.")
                st.balloons()
                # AFTER LOGIN you can manually click Profile page
            else:
                st.error("❌ Invalid username or password")
