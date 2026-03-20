import streamlit as st
from datetime import datetime
from auth_utils import decode_jwt, get_user

st.header("🔒 Protected Profile Page")

token = st.session_state.get("token", None)

if not token:
    st.error("🚫 Access Denied - Please login first")
    st.info("💡 JWT token must be in session state")
else:
    decoded = decode_jwt(token)
    if "error" in decoded:
        st.error(f"❌ {decoded['error']}")
    else:
        username = decoded["sub"]
        user = get_user(username)

        if user:
            col1, col2, col3 = st.columns(3)
            col1.metric("👤 Username", user["username"])
            col2.metric("📧 Email", user["email"])
            joined = user["created_at"][:10] if user["created_at"] else "N/A"
            col3.metric("📅 Joined", joined)

            st.success("✅ Profile loaded successfully!")
            st.caption("🔑 This page only shows with valid JWT")

            with st.expander("🔍 JWT Token Details"):
                st.json(
                    {
                        "Username": decoded["sub"],
                        "Issued": str(datetime.fromtimestamp(decoded["iat"])),
                        "Expires": str(datetime.fromtimestamp(decoded["exp"])),
                        "Token Preview": token[:60] + "...",
                    }
                )
        else:
            st.error("❌ User not found in database")
