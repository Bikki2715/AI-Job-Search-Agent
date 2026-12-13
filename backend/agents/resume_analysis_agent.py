
from typing import Dict, Any
from backend.utils.resume_parser import extract_resume_text


class ResumeAnalysisAgent:
    """Agent responsible for analyzing resume information."""

    def __init__(self):
        self.agent_name = "Resume Analysis Agent"

    def analyze_resume(self, resume_text: str) -> Dict[str, Any]:
        """Analyze extracted resume text."""

        if not resume_text.strip():
            raise ValueError("Resume text cannot be empty.")

        analysis = {
            "agent": self.agent_name,
            "resume_text": resume_text,
            "skills": self.extract_skills(resume_text),
            "education": self.extract_education(resume_text),
            "experience": self.extract_experience(resume_text),
            "projects": self.extract_projects(resume_text),
            "certifications": self.extract_certifications(resume_text),
            "status": "Text received successfully"
        }

        return analysis

    def analyze_resume_file(self, file_path: str) -> Dict[str, Any]:
        """Extract and analyze a resume file."""

        resume_text = extract_resume_text(file_path)

        return self.analyze_resume(resume_text)

    def extract_skills(self, resume_text: str) -> list:
        """Identify technical skills mentioned in resume text."""

        technical_skills = [
            "Python", "SQL", "MySQL", "PostgreSQL", "Power BI", "Excel",
            "Tableau", "Pandas", "NumPy", "Matplotlib", "Java", "C++",
            "HTML", "CSS", "JavaScript", "FastAPI", "Flask", "Django",
            "Machine Learning", "Deep Learning"
        ]

        found_skills = []
        resume_lower = resume_text.lower()

        for skill in technical_skills:
            if skill.lower() in resume_lower:
                found_skills.append(skill)

        return found_skills

    def extract_education(self, resume_text: str) -> list:
        """Identify education details from resume text."""

        education_keywords = [
            "B.Tech", "B.E.", "B.Sc", "B.Com", "BCA", "MCA",
            "M.Tech", "M.Sc", "MBA", "Bachelor", "Master",
            "Intermediate", "Diploma", "High School"
        ]

        education_details = []

        for line in resume_text.splitlines():
            for keyword in education_keywords:
                if keyword.lower() in line.lower():
                    education_details.append(line.strip())
                    break

        return education_details

    def extract_experience(self, resume_text: str) -> list:
        """Identify work experience and internship details."""

        experience_keywords = [
            "intern",
            "internship",
            "work experience",
            "professional experience",
            "employment",
            "fresher",
            "years of experience"
        ]

        experience_details = []

        for line in resume_text.splitlines():
            for keyword in experience_keywords:
                if keyword.lower() in line.lower():
                    experience_details.append(line.strip())
                    break

        return experience_details

    
    def extract_projects(self, resume_text: str) -> list:
        """Extract actual project details while ignoring section headings."""

        project_headings = [
            "projects",
            "academic projects",
            "personal projects",
            "project experience",
            "academic project",
            "personal project"
        ]

        other_section_headings = [
            "education",
            "technical skills",
            "skills",
            "work experience",
            "professional experience",
            "experience",
            "certifications",
            "achievements",
            "languages",
            "interests",
            "activities"
        ]

        project_details = []
        inside_projects_section = False

        for line in resume_text.splitlines():
            cleaned_line = line.strip()

            if not cleaned_line:
                continue

            normalized_line = cleaned_line.lower().strip(": ")

            if normalized_line in project_headings:
                inside_projects_section = True
                continue

            if normalized_line in other_section_headings:
                inside_projects_section = False
                continue

            if inside_projects_section:
                project_details.append(cleaned_line)

        return project_details

    
    def extract_certifications(self, resume_text: str) -> list:
        """Extract certification details while ignoring section headings."""

        certification_headings = [
            "certifications",
            "certification",
            "licenses and certifications",
            "courses and certifications",
            "training and certifications"
        ]

        other_section_headings = [
            "education",
            "skills",
            "technical skills",
            "projects",
            "academic projects",
            "personal projects",
            "work experience",
            "professional experience",
            "experience",
            "achievements",
            "languages",
            "interests",
            "activities"
        ]

        certification_keywords = [
            "certified",
            "certificate",
            "certification",
            "course completion",
            "professional certificate",
            "training certificate"
        ]

        certification_details = []
        inside_certifications_section = False

        for line in resume_text.splitlines():
            cleaned_line = line.strip()

            if not cleaned_line:
                continue

            normalized_line = cleaned_line.lower().strip(": ")

            if normalized_line in certification_headings:
                inside_certifications_section = True
                continue

            if normalized_line in other_section_headings:
                inside_certifications_section = False
                continue

            if inside_certifications_section:
                certification_details.append(cleaned_line)
                continue

            if any(
                keyword in cleaned_line.lower()
                for keyword in certification_keywords
            ):
                certification_details.append(cleaned_line)

        return certification_details
