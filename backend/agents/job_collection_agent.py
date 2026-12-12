from typing import List, Dict, Any
import requests
class JobCollectionAgent:
    """Agent responsible for collecting job opportunities."""

    def __init__(self):
        self.agent_name = "Job Collection Agent"
        self.jobs = []
    def fetch_jobs_from_api(self, api_url: str) -> List[Dict[str, Any]]:
        """Fetch job listings from an API."""

        try:
            response = requests.get(api_url, timeout=15)

            response.raise_for_status()

            jobs_data = response.json()

            if isinstance(jobs_data, list):
                self.jobs.extend(jobs_data)

            elif isinstance(jobs_data, dict):
                self.jobs.extend(jobs_data.get("jobs", []))

            return self.jobs

        except requests.exceptions.RequestException as error:
            print(f"API request failed: {error}")
            return []

        except ValueError:
            print("Invalid JSON response received from API.")
            return []
    def validate_job(self, job: Dict[str, Any]) -> bool:
        """Validate essential job information."""

        required_fields = [
            "title",
            "company",
            "location",
            "apply_url"
        ]

        for field in required_fields:
            if not job.get(field):
                return False

        return True
    def filter_valid_jobs(self, jobs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Filter and return only valid job records."""

        valid_jobs = []

        for job in jobs:
            if self.validate_job(job):
                valid_jobs.append(job)

        return valid_jobs
    def remove_duplicates(self, jobs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate job listings."""

        unique_jobs = []
        seen_jobs = set()

        for job in jobs:
            job_key = (
                job["title"].strip().lower(),
                job["company"].strip().lower(),
                job["location"].strip().lower()
            )

            if job_key not in seen_jobs:
                seen_jobs.add(job_key)
                unique_jobs.append(job)

        return unique_jobs
    def process_jobs(self, jobs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Validate jobs and prevent duplicates across collection batches."""

        valid_jobs = self.filter_valid_jobs(jobs)
        unique_jobs = self.remove_duplicates(valid_jobs)

        existing_keys = {
            (
                job["title"].strip().lower(),
                job["company"].strip().lower(),
                job["location"].strip().lower()
            )
            for job in self.jobs
        }

        new_jobs = []

        for job in unique_jobs:
            job_key = (
                job["title"].strip().lower(),
                job["company"].strip().lower(),
                job["location"].strip().lower()
            )

            if job_key not in existing_keys:
                existing_keys.add(job_key)
                new_jobs.append(job)

        self.jobs.extend(new_jobs)

        return new_jobs
    def search_jobs(self, keyword: str) -> List[Dict[str, Any]]:
        """Search collected jobs using a keyword."""

        keyword = keyword.strip().lower()

        if not keyword:
            return []

        matching_jobs = []

        for job in self.jobs:
            title = job.get("title", "").lower()

            if keyword in title:
                matching_jobs.append(job)

        return matching_jobs
    def filter_jobs_by_location(self, location: str) -> List[Dict[str, Any]]:
        """Filter collected jobs by location."""

        location = location.strip().lower()

        if not location:
            return []

        matching_jobs = []

        for job in self.jobs:
            job_location = job.get("location", "").lower()

            if location in job_location:
                matching_jobs.append(job)

        return matching_jobs
    def filter_jobs_by_experience(
        self, experience_level: str
    ) -> List[Dict[str, Any]]:
        """Filter jobs by experience requirements."""

        experience_level = experience_level.strip().lower()

        if not experience_level:
            return []

        matching_jobs = []

        for job in self.jobs:
            experience = job.get("experience", "").lower()

            if experience_level in experience:
                matching_jobs.append(job)

        return matching_jobs
    def get_all_jobs(self) -> List[Dict[str, Any]]:
        """Return all collected jobs."""

        return self.jobs
                                    