import streamlit as st
import fitz
import re
import pandas as pd
from streamlit_lottie import st_lottie
import requests

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(
    page_title="Sort Student Records",
    page_icon="📑",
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

# TOP HEADER ANIMATION (Laptop + Charts)
top_sort_anim = load_lottie(
    "https://assets4.lottiefiles.com/packages/lf20_qp1q7mct.json"
)

# Upload Success
upload_anim = load_lottie(
    "https://assets5.lottiefiles.com/packages/lf20_jbrw3hcz.json"
)

# Sorting Animation
sorting_anim = load_lottie(
    "https://assets1.lottiefiles.com/packages/lf20_x62chJ.json"
)

# Final Celebration
done_anim = load_lottie(
    "https://assets9.lottiefiles.com/packages/lf20_obhph3sh.json"
)

# -----------------------------------
# READ PDF
# -----------------------------------
def extract_text(file):
    try:
        doc = fitz.open(stream=file.read(), filetype="pdf")
        text = ""

        for page in doc:
            text += page.get_text() + "\n"

        return text

    except Exception as e:
        st.error(f"Failed to read PDF: {e}")
        return ""

# -----------------------------------
# PARSE RECORDS
# -----------------------------------
def parse_records(text):

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    records = []
    i = 0

    while i < len(lines) - 3:

        if re.match(r"Student\d+", lines[i]):

            name = lines[i]
            sid = lines[i + 1]
            branch = lines[i + 2]
            section = lines[i + 3]

            records.append(
                [name, sid, branch, section]
            )

            i += 4

        else:
            i += 1

    return records

# -----------------------------------
# UI START
# -----------------------------------
st.title("📑 Sort Student Records by Branch")

# NEW HEADER ANIMATION
if top_sort_anim:
    st_lottie(top_sort_anim, height=260, key="top_sort")

file = st.file_uploader(
    "Upload your student PDF",
    type=["pdf"]
)

if file:

    # Upload Success
    st.success("📁 PDF Uploaded Successfully!")

    if upload_anim:
        st_lottie(upload_anim, height=180, key="upload")

    raw_text = extract_text(file)
    records = parse_records(raw_text)

    if not records:
        st.warning("No valid student records found.")

    else:

        df = pd.DataFrame(
            records,
            columns=["Name", "ID", "Branch", "Section"]
        )

        # Preview
        st.subheader("📋 Preview (First 5 Records)")
        st.dataframe(df.head(5), use_container_width=True)

        # Sorting Animation
        st.info("🔄 Sorting Your Records...")

        if sorting_anim:
            st_lottie(sorting_anim, height=180, key="sorting")

        # Sort Logic
        if df["Branch"].tolist() == sorted(df["Branch"].tolist()):
            sorted_df = df
            st.success("✅ Already Sorted by Branch")

        else:
            sorted_df = df.sort_values(
                by="Branch"
            ).reset_index(drop=True)

        # Final Output
        st.subheader("📌 Final Output")
        st.dataframe(sorted_df, use_container_width=True)

        # Final Success
        st.success("🎉 Sorting Completed Successfully!")

        if done_anim:
            st_lottie(done_anim, height=220, key="done")

        # Download
        csv = sorted_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download Sorted File",
            data=csv,
            file_name="sorted_students.csv",
            mime="text/csv"
        )

else:
    st.info("Please upload a student PDF file.")