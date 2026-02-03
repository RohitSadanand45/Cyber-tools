import streamlit as st
from cryptography.fernet import Fernet, InvalidToken
import base64

# ---------------- DARK BACKGROUND ---------------- #

def add_dark_bg():
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(
                135deg,
                rgba(0, 0, 0, 0.95),
                rgba(10, 20, 40, 0.95)
            );
        }
        h1, h2, h3, p, label {
            color: white !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
def add_dark_bg():
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(
                135deg,
                rgba(0, 0, 0, 0.95),
                rgba(10, 20, 40, 0.95)
            );
        }

        /* -------- TEXT COLOR -------- */
        h1, h2, h3, p, label {
            color: white !important;
        }

        /* -------- BUTTON STYLE -------- */
        div.stButton > button {
            background-color: #1f6feb !important;   /* BLUE */
            color: white !important;
            border-radius: 8px;
            border: none;
            padding: 0.6em 1.2em;
            font-size: 16px;
            font-weight: 600;
        }

        div.stButton > button:hover {
            background-color: #1158c7 !important;   /* DARKER BLUE */
            color: white !important;
        }

        div.stButton > button:active {
            background-color: #0b3d91 !important;
            color: white !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


# ---------------- STREAMLIT PAGE ---------------- #

def app():
    add_dark_bg()

    st.markdown(
        "<h1 style='text-align:center;'> File Decryption Tool</h1>",
        unsafe_allow_html=True
    )

    encrypted_file = st.file_uploader(
        "Upload encrypted file (.enc)",
        type=["enc"]
    )

    secret_key = st.text_input(
        "Enter Secret Key (paste exactly as generated)",
        type="password"
    )

    if st.button("Decrypt File"):

        if encrypted_file is None or secret_key.strip() == "":
            st.warning("⚠️ Please upload a file and enter the secret key")
            return

        # ✅ CLEAN & VALIDATE KEY
        clean_key = secret_key.strip()

        try:
            # Validate base64 format
            base64.urlsafe_b64decode(clean_key)

            cipher = Fernet(clean_key.encode())
            decrypted_data = cipher.decrypt(encrypted_file.read())

            original_filename = encrypted_file.name.replace(".enc", "")

            st.success("✅ File decrypted successfully!")

            st.download_button(
                label="Download Decrypted File",
                data=decrypted_data,
                file_name=original_filename,
                mime="application/octet-stream"
            )

        except (InvalidToken, ValueError):
            st.error(
                "❌ Decryption failed. Invalid key or corrupted encrypted file."
            )

    st.caption(
        "⚠️ The secret key must be exactly the same key generated during encryption."
    )
