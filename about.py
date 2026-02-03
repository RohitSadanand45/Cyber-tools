import streamlit as st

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

        h1, h2, h3, p, li {
            color: white !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# ---------------- ABOUT PAGE ---------------- #

def app():
    add_dark_bg()

    st.markdown(
        "<h1 style='text-align:center;'>About Us</h1>",
        unsafe_allow_html=True
    )

    st.write(
        """
        We are a team that developed the **Cybersecurity Tool** as part of a  
        **Real-Time Project** with the goal of providing multiple cybersecurity
        services on a **single unified platform**.

        ### 🔐 Services Offered
        - Phishing Detection  
        - Malware Analysis  
        - Brute Force Attack Detection  
        - File Encryption  
        - File Decryption  

        ### 🛠️ Technology Used
        - Python  
        - Streamlit Framework  

        This tool helps users identify threats, protect data, and understand
        cybersecurity risks in a **simple, interactive, and user-friendly way**.
        """
    )
