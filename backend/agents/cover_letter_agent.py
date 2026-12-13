
from typing import Dict, Any, List


class CoverLetterAgent:
    """Agent responsible for generating job-specific cover letters."""

    def __init__(self):
        self.agent_name = "Cover Letter Generation Agent"

    def generate_cover_letter(
        self,
        candidate_name: str,
        target_role: str,
        company_name: str,
        candidate_skills: List[str]
    ) -> Dict[str, Any]:
        """Generate a professional cover letter introduction."""

        skills = ", ".join(candidate_skills)

        introduction = (
            f"Dear Hiring Manager,\n\n"
            f"I am writing to express my interest in the "
            f"{target_role} position at {company_name}. "
            f"With knowledge of {skills}, I am eager to apply "
            f"my technical skills and contribute to your team."
        )

        return {
            "agent": self.agent_name,
            "candidate_name": candidate_name,
            "target_role": target_role,
            "company_name": company_name,
            "introduction": introduction
        }

    def generate_cover_letter_body(
        self,
        candidate_projects: List[str],
        relevant_experience: str,
        job_description: str
    ) -> str:
        """Generate the main body using candidate-provided details."""

        body = (
            "During my academic and practical learning, "
            "I have developed technical skills relevant to this role."
        )

        if candidate_projects:
            project_details = "; ".join(candidate_projects)

            body += (
                f"\n\nMy relevant projects include: {project_details}. "
                "These projects helped me strengthen my analytical "
                "thinking and problem-solving skills."
            )

        if relevant_experience.strip():
            body += (
                f"\n\nMy relevant experience includes: "
                f"{relevant_experience}"
            )

        if job_description.strip():
            body += (
                "\n\nI am particularly interested in this opportunity "
                "because my skills and learning align with the "
                "requirements of the position."
            )

        return body

    def generate_cover_letter_closing(
        self,
        candidate_name: str
    ) -> str:
        """Generate a professional cover letter closing."""

        closing = (
            "I would welcome the opportunity to discuss how my "
            "skills and enthusiasm can contribute to your organization. "
            "Thank you for considering my application.\n\n"
            "Sincerely,\n"
            f"{candidate_name}"
        )

        return closing

    def generate_complete_cover_letter(
        self,
        candidate_name: str,
        target_role: str,
        company_name: str,
        candidate_skills: List[str],
        candidate_projects: List[str],
        relevant_experience: str,
        job_description: str
    ) -> Dict[str, Any]:
        """Generate a complete job-specific cover letter."""

        # Validate essential inputs
        if not candidate_name or not candidate_name.strip():
            raise ValueError("Candidate name cannot be empty.")

        if not target_role or not target_role.strip():
            raise ValueError("Target role cannot be empty.")

        if not company_name or not company_name.strip():
            raise ValueError("Company name cannot be empty.")

        if not candidate_skills:
            raise ValueError("Candidate skills cannot be empty.")

        if not isinstance(candidate_skills, list):
            raise ValueError("Candidate skills must be a list.")

        if not isinstance(candidate_projects, list):
            raise ValueError("Candidate projects must be a list.")

        # Generate introduction
        introduction_result = self.generate_cover_letter(
            candidate_name,
            target_role,
            company_name,
            candidate_skills
        )

        # Generate main body
        body = self.generate_cover_letter_body(
            candidate_projects,
            relevant_experience,
            job_description
        )

        # Generate closing
        closing = self.generate_cover_letter_closing(
            candidate_name
        )

        # Combine all sections
        complete_letter = (
            introduction_result["introduction"]
            + "\n\n"
            + body
            + "\n\n"
            + closing
        )

        return {
            "agent": self.agent_name,
            "candidate_name": candidate_name,
            "target_role": target_role,
            "company_name": company_name,
            "cover_letter": complete_letter
        }
