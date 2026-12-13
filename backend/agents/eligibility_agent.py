
from typing import Dict, Any, List


class EligibilityAgent:
    """Agent responsible for checking job eligibility."""

    def __init__(self):
        self.agent_name = "Eligibility Agent"

    def check_eligibility(self, job: Dict[str, Any]) -> bool:
        """Check whether a job contains the required information."""

        if not job:
            return False

        required_fields = ["title", "company", "location", "experience"]

        for field in required_fields:
            if not job.get(field):
                return False

        return True

    def check_experience_eligibility(self, job: Dict[str, Any]) -> bool:
        """Check whether a job is suitable for freshers."""

        experience = str(job.get("experience", "")).lower().strip()

        eligible_experience = [
            "fresher",
            "freshers",
            "entry level",
            "entry-level",
            "0-1 years",
            "0-1 year",
            "0 years",
            "no experience"
        ]

        for level in eligible_experience:
            if level in experience:
                return True

        return False

    def check_role_eligibility(self, job: Dict[str, Any]) -> bool:
        """Check whether a job matches target career roles."""

        title = str(job.get("title", "")).lower()

        eligible_roles = [
            "data analyst",
            "sql developer",
            "power bi developer",
            "business analyst",
            "python developer",
            "data engineer",
            "bi developer",
            "reporting analyst"
        ]

        for role in eligible_roles:
            if role in title:
                return True

        return False

    def check_location_eligibility(
        self,
        job: Dict[str, Any],
        preferred_locations: List[str]
    ) -> bool:
        """Check whether a job matches preferred locations."""

        job_location = str(job.get("location", "")).lower().strip()

        if not job_location or not preferred_locations:
            return False

        for location in preferred_locations:
            if location.lower().strip() in job_location:
                return True

        return False

    def check_skill_eligibility(
        self,
        job: Dict[str, Any],
        candidate_skills: List[str]
    ) -> Dict[str, Any]:
        """Compare job requirements with candidate skills."""

        required_skills = job.get("required_skills", [])

        if not isinstance(required_skills, list):
            required_skills = []

        candidate_skills_lower = {
            skill.lower().strip()
            for skill in candidate_skills
            if isinstance(skill, str)
        }

        matched_skills = []
        missing_skills = []

        for skill in required_skills:
            if not isinstance(skill, str):
                continue

            if skill.lower().strip() in candidate_skills_lower:
                matched_skills.append(skill)
            else:
                missing_skills.append(skill)

        return {
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "match_percentage": (
                round(
                    len(matched_skills) / len(required_skills) * 100, 2
                )
                if required_skills else 0
            )
        }

    def evaluate_job(
        self,
        job: Dict[str, Any],
        preferred_locations: List[str],
        candidate_skills: List[str]
    ) -> Dict[str, Any]:
        """Evaluate a job using all eligibility checks."""

        valid_job = self.check_eligibility(job)
        experience_eligible = self.check_experience_eligibility(job)
        role_eligible = self.check_role_eligibility(job)

        location_eligible = self.check_location_eligibility(
            job,
            preferred_locations
        )

        skill_analysis = self.check_skill_eligibility(
            job,
            candidate_skills
        )

        overall_eligible = (
            valid_job
            and experience_eligible
            and role_eligible
            and location_eligible
        )

        return {
            **job,
            "job_title": job.get("title", ""),
            "company": job.get("company", ""),
            "experience": job.get("experience", ""),
            "required_education": job.get("required_education", ""),
            "valid_job": valid_job,
            "experience_eligible": experience_eligible,
            "role_eligible": role_eligible,
            "location_eligible": location_eligible,
            "skill_analysis": skill_analysis,
            "overall_eligible": overall_eligible
        }

    def filter_eligible_jobs(
        self,
        jobs: List[Dict[str, Any]],
        preferred_locations: List[str],
        candidate_skills: List[str]
    ) -> List[Dict[str, Any]]:
        """Evaluate multiple jobs and return eligible positions."""

        eligible_jobs = []

        for job in jobs:
            result = self.evaluate_job(
                job,
                preferred_locations,
                candidate_skills
            )

            if result["overall_eligible"]:
                eligible_jobs.append(result)

        return eligible_jobs

    def generate_eligibility_summary(
        self,
        total_jobs: int,
        eligible_jobs: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Generate a summary of job eligibility results."""

        eligible_count = len(eligible_jobs)
        rejected_count = total_jobs - eligible_count

        return {
            "total_jobs": total_jobs,
            "eligible_jobs": eligible_count,
            "rejected_jobs": rejected_count,
            "eligibility_rate": (
                round((eligible_count / total_jobs) * 100, 2)
                if total_jobs > 0 else 0
            )
        }
