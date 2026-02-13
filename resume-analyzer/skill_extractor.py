import re
def load_skills(skills_file_path):
    '''
    Loads skill keywordscfrom a text file.
    '''
    with open(skills_file_path,'r',encoding='utf-8') as file:
        skills =[line.strip().lower() for line in file if line.strip()]
    return skills
def extract_skills(text,skills_list):
    '''Extracts skills from given text using keyword matching.'''
    text = text.lower()
    found_skills = set()
    for skill in skills_list:
        '''match whole words (avoid partial matches)'''
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text):
            found_skills.add(skill)
    return found_skills