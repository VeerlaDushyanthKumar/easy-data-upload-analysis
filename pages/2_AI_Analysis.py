import streamlit as st
from transformers import pipeline
import pytesseract
from PIL import Image
import PyPDF2
import re
from collections import Counter

st.title("🤖 AI-Powered Analysis")

# -----------------------------------
# FILE READING FUNCTIONS
# -----------------------------------
def extract_text_from_pdf(file_path):
    text = ""
    with open(file_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)

        for page in reader.pages:
            t = page.extract_text()
            if t:
                text += t + "\n"

    return text


def extract_text_from_image(file_path):
    image = Image.open(file_path)
    return pytesseract.image_to_string(image)


# -----------------------------------
# LOAD MODEL ONCE
# -----------------------------------
if "hf_summarizer" not in st.session_state:
    with st.spinner("Loading AI model..."):
        st.session_state.hf_summarizer = pipeline(
            "summarization",
            model="Falconsai/text_summarization"
        )

# -----------------------------------
# CHECK FILE UPLOADED
# -----------------------------------
if "uploaded_file_name" not in st.session_state:
    st.warning("Please upload a file first.")

else:
    file_path = "uploaded_file"
    content = ""

    # -----------------------------------
    # READ FILE
    # -----------------------------------
    with st.spinner("Reading file..."):

        if st.session_state.uploaded_file_name.endswith(".pdf"):
            content = extract_text_from_pdf(file_path)

        elif st.session_state.uploaded_file_name.endswith(
            (".jpg", ".jpeg", ".png")
        ):
            content = extract_text_from_image(file_path)

        elif st.session_state.uploaded_file_name.endswith(".txt"):
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

    # -----------------------------------
    # IF CONTENT FOUND
    # -----------------------------------
    if content.strip():

        # Save RAW text for Ask AI page
        st.session_state.file_text_raw = content

        st.subheader("📄 Original Content")
        st.text_area(
            "Extracted Text",
            content[:3000],
            height=300
        )

        st.subheader("🧠 Summary")

        # -----------------------------------
        # SPLIT LINES
        # -----------------------------------
        lines = [line.strip() for line in content.splitlines() if line.strip()]

        # -----------------------------------
        # TRY STRUCTURED RECORD DETECTION
        # Supports:
        # Student / Staff / Employee / Office Data
        # -----------------------------------
        records = []

        i = 0
        while i + 3 < len(lines):

            name = lines[i]
            second = lines[i + 1]
            third = lines[i + 2]
            fourth = lines[i + 3]

            # Check if line2 looks like ID
            if re.search(r'\d', second):

                records.append({
                    "name": name,
                    "id": second,
                    "dept": third,
                    "extra": fourth
                })

                i += 4

            else:
                i += 1

        # -----------------------------------
        # IF STRUCTURED DATA FOUND
        # -----------------------------------
        if len(records) >= 3:

            total = len(records)

            dept_counts = Counter([r["dept"] for r in records])
            extra_counts = Counter([r["extra"] for r in records])

            summary = f"📌 Total Records: {total}\n\n"

            summary += "🏢 Department / Category Count:\n"
            for k, v in dept_counts.items():
                summary += f"{k}: {v}\n"

            summary += "\n📂 Group Wise Count:\n"
            for k, v in extra_counts.items():
                summary += f"{k}: {v}\n"

            summary += "\n👀 Preview:\n"

            for r in records[:5]:
                summary += f"{r['name']} | {r['id']} | {r['dept']} | {r['extra']}\n"

            st.session_state.file_summary = summary
            st.success(summary)

        # -----------------------------------
        # NORMAL ARTICLE / PARAGRAPH FILE
        # -----------------------------------
        else:

            with st.spinner("Generating AI Summary..."):

                summary = st.session_state.hf_summarizer(
                    content[:1000],
                    max_length=120,
                    min_length=30,
                    do_sample=False
                )[0]["summary_text"]

            st.session_state.file_summary = summary
            st.success(summary)

    else:
        st.error("No readable content found.")