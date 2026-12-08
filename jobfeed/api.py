"""HTTP API for the fresher job feed."""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI

from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

app = FastAPI(title="Fresher Job Feed API")


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = None,
    q: Optional[str] = None,
    fresher_only: bool = True,
):
    """Return cleaned jobs filtered by city and role query, sorted newest first."""
    jobs = load(str(DATA_PATH))
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)
