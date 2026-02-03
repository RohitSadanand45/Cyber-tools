import streamlit as st
import re
import base64

# ---------------- BACKGROUND + TEXT COLOR (NO IMAGE) ---------------- #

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

        /* ---------- FORCE TEXT COLOR WHITE ---------- */
        h1, h2, h3, h4, h5, h6,
        p, span, label, div,
        .stMarkdown, .stTextInput label,
        .stCaption {
            color: white !important;
        }

        /* Input box */
        input {
            color: white !important;
            background-color: rgba(0,0,0,0.6) !important;
        }

        input::placeholder {
            color: #cccccc !important;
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

# ---------------- UTILITY FUNCTIONS ---------------- #

def is_ip_address(url):
    ip_pattern = r"(http[s]?://)?(\d{1,3}\.){3}\d{1,3}"
    return re.search(ip_pattern, url)

def phishing_url_detector(url):
    score = 0
    reasons = []

    if len(url) > 75:
        score += 1
        reasons.append("URL length is unusually long")

    if "@" in url:
        score += 1
        reasons.append("URL contains '@' symbol")

    if is_ip_address(url):
        score += 1
        reasons.append("URL uses IP address instead of domain name")

    suspicious_words = [
        "login", "verify", "update", "free",
        "click", "secure", "account", "bank", "confirm"
    ]

    for word in suspicious_words:
        if word in url.lower():
            score += 1
            reasons.append(f"Suspicious word detected: '{word}'")
            break

    if url.count('.') > 4:
        score += 1
        reasons.append("URL contains too many dots")

    if "-" in url:
        score += 1
        reasons.append("URL contains hyphen (-)")

    return score, reasons

# ---------------- STREAMLIT PAGE ---------------- #

def app():

    add_dark_bg()

    st.markdown(
        "<h1 style='text-align:center;'>Phishing URL Detector</h1>",
        unsafe_allow_html=True
    )

    st.subheader("Detect potentially harmful URLs using heuristic analysis")

    st.write(
        "Enter a URL below to check whether it is **Legitimate** or a "
        "**Phishing attempt**, based on common phishing indicators."
    )

    url = st.text_input(
        "Enter URL",
        placeholder="https://example.com"
    )

    if st.button("Check URL"):
        if url.strip() == "":
            st.warning("⚠️ Please enter a URL")
        else:
            score, reasons = phishing_url_detector(url)

            st.markdown("### 🔍 Analysis Result")

            if score >= 3:
                st.error("⚠️ Phishing URL Detected")
            else:
                st.success("✅ Legitimate URL")

            st.write(f"**Risk Score:** {score}")

            if reasons:
                st.markdown("### 🚩 Reasons")
                for r in reasons:
                    st.write(f"- {r}")

            st.markdown("---")
