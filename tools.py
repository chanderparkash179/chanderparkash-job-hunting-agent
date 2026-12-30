import csv
import re
from datetime import date
from pathlib import Path

import requests

APPLICATIONS_DIR = Path("applications")


def read_profile() -> str:
    return Path("profile.md").read_text(encoding="utf-8")


def search_jobs(keyword: str) -> str:
    response = requests.get(
        "https://himalayas.app/jobs/api/search",
        params={"q": keyword, "country": "PK"},
        timeout=30,
    )
    response.raise_for_status()

    jobs = [j for j in response.json()["jobs"] if "18+" not in j["title"]][:6]
    if not jobs:
        return "No jobs found. Try a shorter or more general keyword."

    lines = []
    for job in jobs:
        level = ", ".join(job.get("seniority") or ["not stated"])
        excerpt = (job.get("excerpt") or "")[:300]
        lines.append(
            f"- {job['title']} at {job['companyName']} | level: {level} | {job['guid']}\n"
            f"  {excerpt}"
        )

    return "Jobs open to Pakistan, from himalayas.app:\n" + "\n".join(lines)


def save_application(company: str, job_title: str, url: str, letter: str) -> str:
    APPLICATIONS_DIR.mkdir(exist_ok=True)
    slug = re.sub(r"[^a-z0-9]+", "-", f"{company} {job_title}".lower()).strip("-")[:80]
    (APPLICATIONS_DIR / f"{slug}.md").write_text(letter, encoding="utf-8")

    tracker = APPLICATIONS_DIR / "tracker.csv"
    is_new = not tracker.exists()
    with tracker.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["date", "company", "job", "url", "status"])
        writer.writerow([date.today(), company, job_title, url, "draft"])

    return f"Saved applications/{slug}.md and updated the tracker."


FUNCTIONS = {
    "read_profile": read_profile,
    "search_jobs": search_jobs,
    "save_application": save_application,
}


def describe_tool(name: str, description: str, **arguments: str) -> dict:
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {
                    k: {"type": "string", "description": v}
                    for k, v in arguments.items()
                },
                "required": list(arguments),
            },
        },
    }


TOOLS = [
    describe_tool(
        "read_profile",
        "Read the user's skills, experience, and target roles.",
    ),
    describe_tool(
        "search_jobs",
        "Search live remote jobs open to candidates in Pakistan.",
        keyword="One or two words, e.g. 'java'",
    ),
    describe_tool(
        "save_application",
        "Save a draft application letter locally and log it in the tracker.",
        company="Company name",
        job_title="Job title",
        url="Link to the job",
        letter="The full draft letter",
    ),
]
