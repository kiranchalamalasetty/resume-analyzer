from flask import Flask, render_template, request
import os
from resume_parser import extract_text_from_pdf
from skill_extractor import load_skills, extract_skills
from matcher import match_skills

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

SKILLS_FILE = 'data/skills_list.txt'

@app.route('/',methods=['GET','POST'])
def index():
    result = None

    if request.method == 'POST':
        '''1. Get uploaded resume'''
        resume_file = request.files.get('resume')
        job_description = request.form.get('job_description')

        if resume_file and job_description:
            resume_path = os.path.join(UPLOAD_FOLDER, resume_file.filename)
            resume_file.save(resume_path)

            # 2. Extract resume text
            resume_text = extract_text_from_pdf(resume_path)

            # 3. Load skills list 
            skills_list = load_skills(SKILLS_FILE)
            
            # 4. Extract skills
            resume_skills = extract_skills(resume_text, skills_list)
            job_skills = extract_skills(job_description, skills_list)

            # 5. Match skills
            result = match_skills(resume_skills, job_skills)

    return render_template('index.html', result=result)
if __name__ == '__main__':
    app.run(debug=True)    