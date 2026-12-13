from backend.agents.resume_customization_agent import ResumeCustomizationAgent
from langgraph.graph import StateGraph, START, END
from backend.agents.resume_analysis_agent import ResumeAnalysisAgent
from backend.workflows.job_search_state import JobSearchState
from backend.agents.job_collection_agent import JobCollectionAgent
from backend.agents.eligibility_agent import EligibilityAgent
from backend.agents.resume_matching_agent import ResumeMatchingAgent
from backend.agents.cover_letter_agent import CoverLetterAgent

def validate_resume(state: JobSearchState) -> dict:
    """Check whether resume text is available."""

    resume_text = state.get("resume_text", "")

    if not resume_text.strip():
        return {
            "resume_valid": False,
            "messages": [
                "Resume validation failed: No resume text provided."
            ]
        }

    return {
        "resume_valid": True,
        "messages": ["Resume validation successful."]
    }
def route_after_validation(state: JobSearchState) -> str:
    """Decide whether the workflow should continue."""

    if state.get("resume_valid", False):
        return "continue"

    return "stop"

def collect_jobs(state: JobSearchState) -> dict:
    """Collect and process available job listings."""

    agent = JobCollectionAgent()

    # Accept externally supplied jobs when available
    supplied_jobs = state.get("jobs", [])

    if supplied_jobs:
        jobs = agent.process_jobs(supplied_jobs)
    else:
        jobs = agent.get_all_jobs()

    return {
        "jobs": jobs,
        "messages": [
            f"Job collection completed. {len(jobs)} jobs collected."
        ]
    }


def filter_eligible_jobs(state: JobSearchState) -> dict:
    """Filter collected jobs based on candidate eligibility."""

    agent = EligibilityAgent()

    jobs = state.get("jobs", [])
    preferred_locations = state.get("preferred_locations", [])
    candidate_skills = state.get("candidate_skills", [])

    eligible_jobs = agent.filter_eligible_jobs(
        jobs,
        preferred_locations,
        candidate_skills
    )

    return {
        "eligible_jobs": eligible_jobs,
        "messages": [
            f"Eligibility filtering completed. "
            f"{len(eligible_jobs)} eligible jobs found."
        ]
    }
def analyze_resume(state: JobSearchState) -> dict:
    """Analyze the candidate's resume."""

    agent = ResumeAnalysisAgent()

    resume_text = state.get("resume_text", "")

    analysis = agent.analyze_resume(resume_text)

    return {
        "candidate_skills": analysis.get("skills", []),
        "candidate_education": analysis.get("education", ""),
        "candidate_experience": analysis.get("experience", ""),
        "candidate_projects": analysis.get("projects", []),
        "messages": ["Resume analysis completed."]
    }

def match_resume_with_jobs(state: JobSearchState) -> dict:
    """Match the candidate's resume against eligible jobs."""

    agent = ResumeMatchingAgent()

    eligible_jobs = state.get("eligible_jobs", [])
    candidate_skills = state.get("candidate_skills", [])

    candidate_experience = " ".join(
        state.get("candidate_experience", [])
    )

    candidate_education = " ".join(
        state.get("candidate_education", [])
    )

    matching_results = []

    for job in eligible_jobs:
        result = agent.match_resume_with_job(
            candidate_skills=candidate_skills,
            required_skills=job.get("skill_analysis", {}).get(
                "matched_skills", []
            ) + job.get("skill_analysis", {}).get(
                "missing_skills", []
            ),
            candidate_experience=candidate_experience,
            required_experience=str(job.get("experience", "")),
            candidate_education=candidate_education,
            required_education=str(job.get("required_education", ""))
        )

        matching_results.append({
            "job_title": job.get("job_title", ""),
            "company": job.get("company", ""),
            "matching_result": result
        })

    return {
        "matching_results": matching_results,
        "messages": [
            f"Resume matching completed for "
            f"{len(matching_results)} eligible jobs."
        ]
    }
def customize_resumes(state: JobSearchState) -> dict:
    """Customize the candidate's resume for each eligible job."""

    agent = ResumeCustomizationAgent()

    eligible_jobs = state.get("eligible_jobs", [])
    candidate_name = state.get("candidate_name", "Candidate")
    candidate_skills = state.get("candidate_skills", [])
    resume_text = state.get("resume_text", "")
    candidate_projects = state.get("candidate_projects", [])

    customized_resumes = []

    for job in eligible_jobs:
        required_skills = (
            job.get("skill_analysis", {}).get("matched_skills", [])
            + job.get("skill_analysis", {}).get("missing_skills", [])
        )

        target_role = job.get("job_title", "Entry-Level Position")
        job_description = job.get("description", "")

        result = agent.customize_resume(
            candidate_name=candidate_name,
            target_role=target_role,
            candidate_skills=candidate_skills,
            required_skills=required_skills,
            resume_bullets=candidate_projects,
            resume_text=resume_text,
            job_description=job_description,
            job_keywords=required_skills
        )

        customized_resumes.append({
            "job_title": target_role,
            "company": job.get("company", ""),
            "customization_result": result
        })

    return {
        "customized_resumes": customized_resumes,
        "messages": [
            f"Resume customization completed for "
            f"{len(customized_resumes)} eligible jobs."
        ]
    }
def generate_cover_letters(state: JobSearchState) -> dict:
    """Generate a cover letter for each eligible job."""

    agent = CoverLetterAgent()

    eligible_jobs = state.get("eligible_jobs", [])
    candidate_name = state.get("candidate_name", "Candidate")
    candidate_skills = state.get("candidate_skills", [])
    candidate_projects = state.get("candidate_projects", [])
    candidate_experience = " ".join(
        state.get("candidate_experience", [])
    )

    cover_letters = []

    for job in eligible_jobs:
        target_role = job.get("job_title", "Entry-Level Position")
        company_name = job.get("company", "Company")
        job_description = job.get("description", "")

        result = agent.generate_complete_cover_letter(
            candidate_name=candidate_name,
            target_role=target_role,
            company_name=company_name,
            candidate_skills=candidate_skills,
            candidate_projects=candidate_projects,
            relevant_experience=candidate_experience,
            job_description=job_description
        )

        cover_letters.append({
            "job_title": target_role,
            "company": company_name,
            "cover_letter": result["cover_letter"]
        })

    return {
        "cover_letters": cover_letters,
        "messages": [
            f"Cover letter generation completed for "
            f"{len(cover_letters)} eligible jobs."
        ]
    }
def build_job_search_workflow():
    """Build and compile the complete job search workflow."""

    workflow = StateGraph(JobSearchState)

    # Register workflow nodes
    workflow.add_node("validate_resume", validate_resume)
    workflow.add_node("analyze_resume", analyze_resume)
    workflow.add_node("collect_jobs", collect_jobs)
    workflow.add_node("filter_eligible_jobs", filter_eligible_jobs)
    workflow.add_node("match_resume_with_jobs", match_resume_with_jobs)
    workflow.add_node("customize_resumes", customize_resumes)
    workflow.add_node("generate_cover_letters", generate_cover_letters)

    # Define execution order
    workflow.add_edge(START, "validate_resume")

    workflow.add_conditional_edges(
        "validate_resume",
        route_after_validation,
        {
            "continue": "analyze_resume",
            "stop": END
        }
    )
    workflow.add_edge("analyze_resume", "collect_jobs")
    workflow.add_edge("collect_jobs", "filter_eligible_jobs")
    workflow.add_edge("filter_eligible_jobs", "match_resume_with_jobs")
    workflow.add_edge("match_resume_with_jobs", "customize_resumes")
    workflow.add_edge("customize_resumes", "generate_cover_letters")
    workflow.add_edge("generate_cover_letters", END)

    return workflow.compile()

