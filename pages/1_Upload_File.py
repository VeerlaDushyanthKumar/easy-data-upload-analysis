import streamlit as st
from streamlit_lottie import st_lottie
import requests

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(
    page_title="Upload File",
    page_icon="📁",
    layout="wide"
)

# -----------------------------------
# LOAD LOTTIE
# -----------------------------------
def load_lottie(url):
    try:
        r = requests.get(url)
        if r.status_code == 200:
            return r.json()
    except:
        return None

# SAME DASHBOARD PERSON ANIMATION
dashboard_anim = load_lottie(
    "https://assets2.lottiefiles.com/packages/lf20_49rdyysj.json"
)

# -----------------------------------
# UI
# -----------------------------------
st.title("📁 Upload Your File")

st.write("Supported file types: PDF, TXT, PNG, JPG")

# TOP ANIMATION
if dashboard_anim:
    st_lottie(dashboard_anim, height=280, key="dashboard")

uploaded_file = st.file_uploader(
    "Upload your file here",
    type=["pdf", "txt", "jpg", "jpeg", "png"]
)

# AFTER UPLOAD
if uploaded_file:

    with open("uploaded_file", "wb") as f:
        f.write(uploaded_file.read())

    st.session_state.uploaded_file_name = uploaded_file.name

    st.success(f"✅ Uploaded Successfully: {uploaded_file.name}")

    file_size = round(uploaded_file.size / 1024, 2)

    st.write(f"📄 File Name: {uploaded_file.name}")
    st.write(f"📦 File Size: {file_size} KB")

    st.info("➡️ Now go to AI Analysis page for smart insights.")