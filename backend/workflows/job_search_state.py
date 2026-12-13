
from typing import TypedDict, List, Dict, Any
from typing_extensions import Annotated
import operator


class JobSearchState(TypedDict, total=False):
    """Shared state for the AI Job Search workflow."""

    # Resume validation
    resume_valid: bool
    resume_text: str

    # Candidate information
    candidate_name: str
    candidate_skills: List[str]
    candidate_education: List[str]
    candidate_experience: List[str]
    candidate_projects: List[str]
    preferred_locations: List[str]

    # Job collection and eligibility
    jobs: List[Dict[str, Any]]
    eligible_jobs: List[Dict[str, Any]]

    # Resume matching
    matching_results: List[Dict[str, Any]]

    # Resume customization
    customized_resumes: List[Dict[str, Any]]

    # Cover letter generation
    cover_letters: List[Dict[str, Any]]

    # Workflow messages - append messages from every node
    messages: Annotated[List[str], operator.add]
