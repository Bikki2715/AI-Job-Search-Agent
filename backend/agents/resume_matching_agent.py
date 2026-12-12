from typing import Dict, Any, List


class ResumeMatchingAgent:
    """Agent responsible for matching resumes with job descriptions."""

    def __init__(self):
        self.agent_name = "Resume Matching Agent"

    def calculate_skill_match(
        self,
        candidate_skills: List[str],
        required_skills: List[str]
    ) -> Dict[str, Any]:
        """Calculate the percentage of matching technical skills."""

        candidate_skills_lower = {
            skill.lower().strip() for skill in candidate_skills
        }

        matched_skills = []
        missing_skills = []

        for skill in required_skills:
            if skill.lower().strip() in candidate_skills_lower:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

        match_percentage = (
            round(len(matched_skills) / len(required_skills) * 100, 2)
            if required_skills else 0
        )

        return {
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "match_percentage": match_percentage
        }
    def calculate_experience_match(
        self,
        candidate_experience: str,
        required_experience: str
    ) -> Dict[str, Any]:
        """Compare candidate experience with job requirements."""

        candidate = candidate_experience.lower().strip()
        required = required_experience.lower().strip()

        if not candidate or not required:
            return {
                "experience_match": False,
                "message": "Experience information is missing."
            }

        fresher_keywords = ["fresher", "freshers", "0 years", "no experience"]
        entry_keywords = ["0-1 years", "0-1 year", "entry level", "entry-level"]

        if any(word in required for word in fresher_keywords + entry_keywords):
            if any(word in candidate for word in fresher_keywords + entry_keywords):
                return {
                    "experience_match": True,
                    "message": "Candidate experience matches the entry-level requirement."
                }

        if candidate == required:
            return {
                "experience_match": True,
                "message": "Experience requirements match."
            }

        return {
            "experience_match": False,
            "message": "Experience requirements do not match exactly."
        }
    def calculate_education_match(
        self,
        candidate_education: str,
        required_education: str
    ) -> Dict[str, Any]:
        """Compare candidate education with job requirements."""

        candidate = candidate_education.lower().strip()
        required = required_education.lower().strip()

        if not candidate or not required:
            return {
                "education_match": False,
                "message": "Education information is missing."
            }

        if required in candidate or candidate in required:
            return {
                "education_match": True,
                "message": "Education requirements match."
            }

        return {
            "education_match": False,
            "message": "Education requirements do not match."
        }
    def calculate_overall_match(
        self,
        skill_percentage: float,
        experience_match: bool,
        education_match: bool
    ) -> Dict[str, Any]:
        """Calculate the overall resume-to-job match score."""

        skill_score = skill_percentage * 0.60
        experience_score = 25 if experience_match else 0
        education_score = 15 if education_match else 0

        overall_score = round(
            skill_score + experience_score + education_score, 2
        )

        if overall_score >= 80:
            category = "Excellent Match"
        elif overall_score >= 60:
            category = "Good Match"
        elif overall_score >= 40:
            category = "Average Match"
        else:
            category = "Low Match"

        return {
            "overall_score": overall_score,
            "category": category
        }
    def match_resume_with_job(
        self,
        candidate_skills: List[str],
        required_skills: List[str],
        candidate_experience: str,
        required_experience: str,
        candidate_education: str,
        required_education: str
    ) -> Dict[str, Any]:
        """Generate a complete resume-to-job matching report."""

        skill_result = self.calculate_skill_match(
            candidate_skills, required_skills
        )

        experience_result = self.calculate_experience_match(
            candidate_experience, required_experience
        )

        education_result = self.calculate_education_match(
            candidate_education, required_education
        )

        overall_result = self.calculate_overall_match(
            skill_result["match_percentage"],
            experience_result["experience_match"],
            education_result["education_match"]
        )
        recommendations = self.generate_recommendations(skill_result)

        return {
            "agent": self.agent_name,
            "skill_analysis": skill_result,
            "experience_analysis": experience_result,
            "education_analysis": education_result,
            "overall_analysis": overall_result,
            "recommendations": recommendations
        }
    def generate_recommendations(
        self, skill_analysis: Dict[str, Any]
    ) -> List[str]:
        """Generate recommendations based on missing skills."""

        recommendations = []

        missing_skills = skill_analysis.get("missing_skills", [])

        if missing_skills:
            recommendations.append(
                "Improve these missing skills: " + ", ".join(missing_skills)
            )
        else:
            recommendations.append(
                "Your technical skills match all listed job requirements."
            )

        return recommendations