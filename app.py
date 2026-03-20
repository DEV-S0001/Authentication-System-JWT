import streamlit as st
from auth_utils import init_db, decode_jwt

st.set_page_config(page_title="🔐 JWT Authentication System", layout="wide")

# Init DB once
init_db()

# Initialize session keys
if "token" not in st.session_state:
    st.session_state.token = None

# Sidebar - shows auth status
with st.sidebar:
    st.header("🔐 Authentication")

    if st.session_state.token:
        decoded = decode_jwt(st.session_state.token)
        if "error" not in decoded:
            st.success(f"✅ Logged in as **{decoded['sub']}**")
            st.caption(f"Expires: {decoded['exp']}")
            if st.button("🚪 Logout", use_container_width=True):
                st.session_state.token = None
                st.experimental_rerun()
        else:
            st.error(f"❌ {decoded['error']}")
            if st.button("🔄 Clear Token", use_container_width=True):
                st.session_state.token = None
                st.experimental_rerun()
    else:
        st.info("👋 Not logged in")
        st.caption("Use **Sign Up** or **Login** from the pages sidebar.")

st.title("🔐 JWT Authentication System")
st.write(
    "Use the menu on the left to **Sign Up**, **Login**, and access your **Profile**."
)

st.markdown("---")
st.caption("Passwords: bcrypt hashed | Auth: JWT | DB: SQLite (users.db)")
