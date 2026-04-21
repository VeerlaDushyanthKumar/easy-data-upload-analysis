import streamlit as st
from streamlit_lottie import st_lottie
import requests

# Page config
st.set_page_config(
    page_title="Easy Data Upload and Analysis",
    page_icon="📊",
    layout="wide"
)

# Load animation
def load_lottie_url(url):
    try:
        r = requests.get(url)
        if r.status_code == 200:
            return r.json()
    except:
        return None

lottie = load_lottie_url(
    "https://assets9.lottiefiles.com/packages/lf20_3rwasyjy.json"
)

# Title
st.title("📊 Easy Data Upload and Analysis")

col1, col2 = st.columns([1, 1.2])

with col1:
    st.subheader("Welcome to Your Smart Data Toolkit 🎓")

    st.markdown("""
### 🚀 Workflow

✅ Step 1: Upload your file  
✅ Step 2: Generate AI Summary  
✅ Step 3: Ask Questions from File  
✅ Step 4: Sort Student Records  

### 📂 Supported Files

PDF, TXT, CSV, JPG, PNG

### ✨ Features

- Smart Summarization  
- File Question Answering  
- Record Sorting  
- Beautiful Animations
""")

    if "uploaded_file_name" in st.session_state:
        st.success(f"📁 Current File: {st.session_state.uploaded_file_name}")

with col2:
    if lottie:
        st_lottie(
            lottie,
            height=320, 
            speed=1.1,
            loop=True,
            key="welcome"
        )

st.markdown("---")