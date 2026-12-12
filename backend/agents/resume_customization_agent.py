
from typing import Dict, Any, List


class ResumeCustomizationAgent:
    """Agent responsible for customizing resumes for job opportunities."""

    def __init__(self):
        self.agent_name = "Resume Customization Agent"

    def identify_missing_skills(
        self,
        candidate_skills: List[str],
        required_skills: List[str]
    ) -> Dict[str, Any]:
        """Identify skills missing from the candidate's resume."""

        candidate_skills_lower = {
            skill.lower().strip() for skill in candidate_skills
        }

        missing_skills = []

        for skill in required_skills:
            if skill.lower().strip() not in candidate_skills_lower:
                missing_skills.append(skill)

        return {
            "candidate_skills": candidate_skills,
            "required_skills": required_skills,
            "missing_skills": missing_skills
        }

    def customize_resume_summary(
        self,
        candidate_name: str,
        target_role: str,
        candidate_skills: List[str]
    ) -> str:
        """Generate a professional resume summary."""

        skills = ", ".join(candidate_skills)

        summary = (
            f"{candidate_name} is an aspiring professional seeking "
            f"a {target_role} role, with knowledge of {skills}. "
            f"Eager to apply technical skills, solve practical problems, "
            f"and contribute to organizational goals."
        )

        return summary

    def improve_resume_bullet(self, bullet_point: str) -> str:
        """Improve a resume bullet point using simple formatting."""

        bullet_point = bullet_point.strip()

        if not bullet_point:
            raise ValueError("Resume bullet point cannot be empty.")

        improved_bullet = bullet_point[0].upper() + bullet_point[1:]

        if improved_bullet[-1] not in ".!?":
            improved_bullet += "."

        return improved_bullet

    def identify_missing_keywords(
        self,
        resume_text: str,
        job_description: str,
        keywords: List[str]
    ) -> Dict[str, Any]:
        """Identify job keywords missing from the resume."""

        resume_lower = resume_text.lower()
        job_lower = job_description.lower()

        matched_keywords = []
        missing_keywords = []

        for keyword in keywords:
            keyword_lower = keyword.lower().strip()

            if not keyword_lower:
                continue

            if keyword_lower in resume_lower and keyword_lower in job_lower:
                matched_keywords.append(keyword)

            elif keyword_lower in job_lower:
                missing_keywords.append(keyword)

        return {
            "matched_keywords": matched_keywords,
            "missing_keywords": missing_keywords
        }

    def customize_resume(
        self,
        candidate_name: str,
        target_role: str,
        candidate_skills: List[str],
        required_skills: List[str],
        resume_bullets: List[str],
        resume_text: str,
        job_description: str,
        job_keywords: List[str]
    ) -> Dict[str, Any]:
        """Generate a complete resume customization report."""

        skill_analysis = self.identify_missing_skills(
            candidate_skills, required_skills
        )

        summary = self.customize_resume_summary(
            candidate_name, target_role, candidate_skills
        )

        improved_bullets = [
            self.improve_resume_bullet(bullet)
            for bullet in resume_bullets
        ]

        keyword_analysis = self.identify_missing_keywords(
            resume_text,
            job_description,
            job_keywords
        )

        return {
            "agent": self.agent_name,
            "target_role": target_role,
            "customized_summary": summary,
            "skill_analysis": skill_analysis,
            "improved_bullets": improved_bullets,
            "keyword_analysis": keyword_analysis
        }
