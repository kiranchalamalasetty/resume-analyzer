# 🚀 Resume Analyzer & Job Matcher

A Flask-based web application that analyzes a resume against a job description and calculates a match percentage using skill extraction and keyword matching.

---

## 📌 Features

- Upload Resume (PDF)
- Extract text from resumes automatically
- Analyze job description
- Match skills intelligently
- Display match percentage with progress bar
- Show matched skills and missing skills
- Modern dark UI with CSS styling

---

## 🧠 Tech Stack

- Python
- Flask
- HTML5 & CSS3
- Regex (Skill Extraction)
- PDFPlumber (PDF Parsing)

---

## 📂 Project Structure

resume-analyzer/
│
├── app.py
├── resume_parser.py
├── skill_extractor.py
├── matcher.py
├── requirements.txt
├── README.md
│
├── data/
│   └── skills_list.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

git clone https://github.com/kiranchalamalasetty/resume-analyzer.git  
cd resume-analyzer

### 2️⃣ Install Dependencies

pip install -r requirements.txt

### 3️⃣ Run the Application

python app.py

### 4️⃣ Open Browser

http://127.0.0.1:5000

---

## 🖼️ Application Preview

- Upload Resume
- Paste Job Description
- Click **Analyze Resume**
- View Match Percentage Progress Bar
- View Matched & Missing Skills

---

## 🧩 How It Works

1. Resume PDF text is extracted using pdfplumber
2. Skills are loaded from skills_list.txt
3. Regex-based matching extracts skills from text
4. Match score is calculated using set comparison
5. Results are displayed using Flask templates

---

## 📊 Example Output

Match Percentage: 67%

Matched Skills:
- Python
- Flask

Missing Skills:
- Docker
- AWS

---

## 🔮 Future Improvements

- NLP Skill Extraction using spaCy
- Resume Skill Suggestions
- AI-based Skill Ranking
- Deployment on Render / Railway

---

## 👨‍💻 Author

Chalamalasetty Kiran
Python Developer | Fresher Project

---

## ⭐ If you like this project, give it a star!