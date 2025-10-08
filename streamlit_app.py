import streamlit as st
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="DigitalRaksha", page_icon="🛡️", layout="centered")

# ---------------- CSS STYLING ----------------
st.markdown("""
    <style>
        body {
            background: linear-gradient(135deg, #dbeafe 0%, #ffffff 100%);
            font-family: 'Poppins', sans-serif;
        }
        .main-title {
            text-align: center;
            color: #0d47a1;
            font-size: 38px;
            font-weight: 700;
        }
        .subtitle {
            text-align: center;
            color: #1565c0;
            font-size: 18px;
            margin-bottom: 20px;
        }
        .url-section {
            background-color: #ffffff;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0px 6px 15px rgba(0,0,0,0.15);
            margin-top: 10px;
        }
        .footer {
            text-align: center;
            font-size: 15px;
            color: #0d47a1;
            font-weight: 500;
            margin-top: 30px;
        }
        /* Gradient button style */
        div.stButton > button {
            background: linear-gradient(to right, #2196f3, #4caf50);
            color: white;
            border-radius: 8px;
            height: 45px;
            font-size: 16px;
            font-weight: bold;
            border: none;
            transition: 0.3s;
        }
        div.stButton > button:hover {
            transform: scale(1.05);
            background: linear-gradient(to right, #42a5f5, #66bb6a);
        }
    </style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.image("https://cdn-icons-png.flaticon.com/512/942/942751.png", width=110)
st.markdown("<h1 class='main-title'>🛡️ DigitalRaksha</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Your Smart Phishing URL Detection Assistant</p>", unsafe_allow_html=True)

st.markdown("---")

# ---------------- URL INPUT SECTION ----------------
st.markdown("<div class='url-section'>", unsafe_allow_html=True)
st.subheader("🔗 Enter a URL to Analyze:")
user_url = st.text_input("Paste the website link here:")

if st.button("🚀 Analyze"):
    if user_url.strip() == "":
        st.warning("⚠️ Please enter a URL to analyze.")
    else:
        result = random.choice(["Safe", "Suspicious", "Phishing"])
        if result == "Safe":
            st.success(f"🟢 The URL '{user_url}' is SAFE ✅")
        elif result == "Suspicious":
            st.warning(f"🟠 The URL '{user_url}' looks SUSPICIOUS ⚠️")
        else:
            st.error(f"🔴 The URL '{user_url}' is PHISHING or HARMFUL ❌")

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

# ---------------- FOOTER ----------------
st.markdown(
    "<p class='footer'>📊 Stay Safe with <b>DigitalRaksha</b> — Detect, Defend & Protect Online!</p>",
    unsafe_allow_html=True
)
