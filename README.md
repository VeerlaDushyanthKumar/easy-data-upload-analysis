# Easy Data Upload and Analysis

A smart and user-friendly web application developed using Streamlit that allows users to upload files, analyze data, ask intelligent questions, and sort structured records efficiently.

---

# 📌 Project Description

This project is designed to simplify file handling and data analysis for students, staff members, office users, and general users.

Users can upload files such as PDF, TXT, JPG, JPEG, and PNG formats. The application extracts text, summarizes content using AI, answers user questions based on uploaded files, and sorts structured data automatically.

The project provides an interactive interface with animations for a smooth user experience.

---

# 🚀 Main Features

## 📁 1. Upload File Module

- Upload PDF, TXT, JPG, JPEG, PNG files
- Displays uploaded file name and size
- Upload success animation
- Stores file for other modules

---

## 🤖 2. AI Analysis Module

- Reads uploaded file content
- Extracts text from PDF / Images / TXT
- Detects structured records automatically
- Generates smart summaries
- Shows:
  - Total records
  - Department / Category counts
  - Group-wise counts
  - Preview of data

---

## 💬 3. Ask AI Module

- Ask questions based on uploaded file
- Gives accurate answers from uploaded data

### Example Questions:

- Total students?
- Show CSE students
- What is Student5 branch?
- Give Student10 details

---

## 📑 4. Sort Data Module

- Upload structured PDF data
- Sort records by Branch / Department
- Preview sorted data
- Download sorted CSV file
- Includes animations

---

# 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- PyMuPDF
- PyPDF2
- Pillow
- pytesseract
- Transformers
- PyTorch
- Streamlit Lottie Animations

---

# 💻 Folder Structure

easy-data-upload-app/

│── app.py  
│── requirements.txt  
│── uploaded_file  

│── pages/  
│   ├── 1_Upload_File.py  
│   ├── 2_AI_Analysis.py  
│   ├── 3_Ask_AI.py  
│   └── 4_Sort_Data.py  

---

# ▶️ Complete Setup Process

## Step 1: Install Python

Install Python 3.12 or later.

Check version:

python --version

---

## Step 2: Open Project Folder

Open the project folder in VS Code.

---

## Step 3: Create Virtual Environment

python -m venv venv

Activate Environment (Windows):

venv\Scripts\activate

---

## Step 4: Install Required Libraries

pip install -r requirements.txt

---

## Step 5: Run Project

streamlit run app.py

---

## Step 6: Open Browser

The application opens automatically in your browser.

---

# 📂 Supported File Types

- PDF
- TXT
- JPG
- JPEG
- PNG

---

# 📈 Real Time Uses

- Student Record Management
- Staff Record Analysis
- Office Data Sorting
- File Summarization
- Question Answering from Documents

---

# 🔮 Future Enhancements

- CSV Support
- Excel Support
- Login Authentication
- Database Integration
- Charts Dashboard
- Cloud Deployment

---

# 👨‍💻 Developed By

Veerla Dushyanth Kumar

---

# 📜 Project Type

Educational / Internship / Portfolio Project