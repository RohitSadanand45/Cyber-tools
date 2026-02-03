import streamlit as st
from cryptography.fernet import Fernet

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

        h1, h2, h3, p, li, label {
            color: white !important;
        }

        input {
            color: white !important;
            background-color: rgba(0,0,0,0.6) !important;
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
        "<h1 style='text-align:center;'>File Encryption Tool</h1>",
        unsafe_allow_html=True
    )

    st.subheader("Encrypt files securely using symmetric encryption (AES)")

    st.write(
        """
        Upload a file and generate a secret key to encrypt the file securely.
        The same key will be required later to decrypt the file.
        """
    )

    uploaded_file = st.file_uploader(
        "Upload file to encrypt",
        type=None
    )

    if uploaded_file is not None:

        # Generate encryption key
        key = Fernet.generate_key()
        cipher = Fernet(key)

        file_data = uploaded_file.read()
        encrypted_data = cipher.encrypt(file_data)

        st.markdown("### 🔐 Encryption Key")
        st.code(key.decode())
        st.warning("⚠️ Save this key securely. You will need it to decrypt the file.")

        st.markdown("### 📁 Encrypted File")

        st.download_button(
            label="Download Encrypted File",
            data=encrypted_data,
            file_name=uploaded_file.name + ".enc",
            mime="application/octet-stream"
        )

        st.success("✅ File encrypted successfully!")

    st.markdown("---")
    st.caption(
        "⚠️ This tool uses Fernet (AES) symmetric encryption for educational purposes."
    )
