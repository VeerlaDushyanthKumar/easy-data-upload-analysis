import streamlit as st
import re
from streamlit_lottie import st_lottie
import requests

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(
    page_title="Ask AI",
    page_icon="💬",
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

# SAME SCREENSHOT STYLE ASK AI ANIMATION
ask_anim = load_lottie(
    "https://assets1.lottiefiles.com/packages/lf20_jcikwtux.json"
)

# -----------------------------------
# UI
# -----------------------------------
st.title("💬 Ask the AI")
st.write("🧠 Ask a Question or Filter")

st.caption("Examples: 'List students in Section A', 'Show CSE students', 'Total students'")

# Top animation
if ask_anim:
    st_lottie(ask_anim, height=260, key="ask_ai")

# -----------------------------------
# CHECK DATA
# -----------------------------------
if "file_text_raw" not in st.session_state:
    st.warning("Please upload and analyze file first.")

else:
    text = st.session_state.file_text_raw
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    records = []

    i = 0
    while i < len(lines) - 3:

        if re.match(r"Student\d+", lines[i]):

            name = lines[i]
            sid = lines[i + 1]
            dept = lines[i + 2]
            sec = lines[i + 3]

            records.append({
                "name": name,
                "id": sid,
                "dept": dept,
                "sec": sec
            })

            i += 4
        else:
            i += 1

    st.success("✅ File loaded successfully. Ask any question from your document.")

    # -----------------------------------
    # INPUT
    # -----------------------------------
    q = st.text_input("Enter your question:")

    if q:
        ql = q.lower()
        answer = None

        # -----------------------------------
        # TOTAL STUDENTS
        # -----------------------------------
        if "total" in ql:
            answer = f"📊 Total students are {len(records)}."

        # -----------------------------------
        # DEPARTMENT SEARCH
        # -----------------------------------
        elif any(x in ql for x in ["cse", "ece", "eee", "mech", "civil"]):

            for dep in ["cse", "ece", "eee", "mech", "civil"]:
                if dep in ql:

                    names = [
                        r["name"] for r in records
                        if r["dept"].lower() == dep
                    ]

                    if names:
                        answer = f"🎓 {dep.upper()} Students ({len(names)}):\n\n" + ", ".join(names)
                    else:
                        answer = "No students found."

        # -----------------------------------
        # SECTION SEARCH
        # -----------------------------------
        elif "section a" in ql:
            names = [r["name"] for r in records if r["sec"].lower() == "a"]
            answer = f"📘 Section A Students ({len(names)}):\n\n" + ", ".join(names)

        elif "section b" in ql:
            names = [r["name"] for r in records if r["sec"].lower() == "b"]
            answer = f"📘 Section B Students ({len(names)}):\n\n" + ", ".join(names)

        elif "section c" in ql:
            names = [r["name"] for r in records if r["sec"].lower() == "c"]
            answer = f"📘 Section C Students ({len(names)}):\n\n" + ", ".join(names)

        # -----------------------------------
        # STUDENT DETAILS
        # -----------------------------------
        else:
            for r in records:
                if r["name"].lower() in ql:
                    answer = f"👤 {r['name']} | {r['id']} | {r['dept']} | Section {r['sec']}"
                    break

        # -----------------------------------
        # OUTPUT
        # -----------------------------------
        st.subheader("📌 Answer")

        if answer:
            st.success(answer)
        else:
            st.error("❌ No accurate answer found.")