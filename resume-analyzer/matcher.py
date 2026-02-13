def match_skills(resume_skills,job_skills):
    '''compares resume skills with job skills and calculates match score.'''
    resume_skills = set(resume_skills)
    job_skills = set(job_skills)
    matched_skills = resume_skills.intersection(job_skills)
    missing_skills = job_skills.difference(resume_skills)
    if len(job_skills) == 0:
        match_percentage = 0
    else:
        match_percentage = (len(matched_skills)/len(job_skills))*100
    return {
        'match_percentage': round(match_percentage,2),
        'matched_skills': sorted(matched_skills),
        'missing_skills': sorted(missing_skills),
    }
if __name__ == '__main__':
    resume = {'python','c','c++'}
    job = {'python','sql'}
    result = match_skills(resume,job)
    print(result)