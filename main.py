"""
Opportunity Inbox Copilot — FastAPI Backend
============================================
Pipeline:
  1.  POST /analyze receives raw emails + student profile.
  2.  Gemini LLM extracts structured Opportunity objects from the raw text.
  3.  Deterministic scoring engine ranks opportunities against the student profile.
  4.  Sorted, ranked list is returned to the Streamlit frontend.

Run with:
    py -m uvicorn main:app --reload --port 8000
"""

import os
import json
import re
import logging
from typing import List, Optional

from google import genai
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator

# ──────────────────────────────────────────────────────────────────────────────
# LOGGING
# ──────────────────────────────────────────────────────────────────────────────
logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
log = logging.getLogger(__name__)

# ──────────────────────────────────────────────────────────────────────────────
# GEMINI CONFIG
# ──────────────────────────────────────────────────────────────────────────────
GEMINI_API_KEY_DEFAULT = "AIzaSyAy3k6GW5DvyDf1NHHs0YdjiYbkfvY4R6c"

# Client will be initialized per request or on startup with default
client = None

# Full model path required by the new google-genai SDK
GEMINI_MODEL = "models/gemini-2.5-flash"

# ──────────────────────────────────────────────────────────────────────────────
# PYDANTIC DATA MODELS
# ──────────────────────────────────────────────────────────────────────────────

class StudentProfile(BaseModel):
    degree: str = Field(..., example="BS Computer Science")
    semester: int = Field(..., ge=1, le=8, example=5)
    cgpa: float = Field(..., ge=0.0, le=4.0, example=3.2)
    skills: List[str] = Field(..., example=["Python", "React", "Machine Learning"])
    preferred_type: str = Field(..., example="Internship")


class Opportunity(BaseModel):
    title: str = Field(..., example="Google Summer Internship")
    type: str = Field(..., example="Internship")
    deadline_days_away: int = Field(..., example=14)
    minimum_cgpa: float = Field(..., ge=0.0, le=4.0, example=3.0)
    required_skills: List[str] = Field(default_factory=list, example=["Python", "TensorFlow"])
    contact_link: str = Field(default="", example="https://careers.google.com")
    is_genuine: bool = Field(default=True)
    key_highlights: List[str] = Field(default_factory=list, example=["Paid stipend", "Remote work"])

    @field_validator("deadline_days_away", mode="before")
    @classmethod
    def coerce_deadline_to_int(cls, v):
        """Gemini sometimes returns a float like 30.0 — coerce safely."""
        try:
            return int(float(v))
        except (ValueError, TypeError):
            return 30  # fallback default

    @field_validator("minimum_cgpa", mode="before")
    @classmethod
    def clamp_cgpa(cls, v):
        """Clamp CGPA to valid range 0.0–4.0, defaulting to 0.0 on parse errors."""
        try:
            val = float(v)
            return max(0.0, min(4.0, val))
        except (ValueError, TypeError):
            return 0.0


class AnalyzeRequest(BaseModel):
    student_profile: StudentProfile
    raw_emails: str = Field(..., min_length=10)
    gemini_api_key: Optional[str] = Field(None, description="Dynamic Gemini API Key")


class RankedOpportunity(Opportunity):
    """Opportunity with scoring metadata added after the scoring engine runs."""
    priority_score: int = Field(..., example=75)
    explanation: str = Field(..., example="High priority: Matches 2 skills and deadline is imminent.")


# ──────────────────────────────────────────────────────────────────────────────
# FASTAPI APP + CORS
# ──────────────────────────────────────────────────────────────────────────────
app = FastAPI(
    title="Opportunity Inbox Copilot API",
    description="Extracts and ranks internship/scholarship opportunities from raw emails.",
    version="1.0.0",
)

# Allow all origins so the Streamlit frontend (localhost:8501) can freely call this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ──────────────────────────────────────────────────────────────────────────────
# HEALTH CHECK ENDPOINT
# ──────────────────────────────────────────────────────────────────────────────
@app.get("/health", tags=["System"])
def health_check():
    """Simple liveness probe — confirm the server is up."""
    return {"status": "active"}


# ──────────────────────────────────────────────────────────────────────────────
# STEP 1 — AI EXTRACTION HELPER
# ──────────────────────────────────────────────────────────────────────────────
def extract_opportunities_with_llm(raw_emails: str, api_key: str) -> List[Opportunity]:
    """
    Send raw email text to Gemini and parse the response into Opportunity objects.
    """
    # Initialize client with provided key
    current_client = genai.Client(api_key=api_key)

    prompt = f"""
You are an AI assistant that extracts structured opportunity data from raw emails.

Read the email text below. Identify only GENUINE opportunities such as:
- Internships
- Scholarships
- Competitions
- Job openings

Ignore any spam, promotional newsletters, or irrelevant content.

For each genuine opportunity, output a JSON object with EXACTLY these fields:
{{
  "title": "<opportunity title>",
  "type": "<Internship | Scholarship | Competition | Job>",
  "deadline_days_away": <integer, days from today; use 30 if unknown>,
  "minimum_cgpa": <float between 0.0 and 4.0; use 0.0 if not mentioned>,
  "required_skills": ["<skill1>", "<skill2>"],
  "contact_link": "<URL or email; empty string if not found>",
  "is_genuine": true,
  "key_highlights": ["<2 to 3 very short, punchy bullet points summarizing the best perks or most critical requirements, e.g. 'Paid stipend', 'Remote-friendly', 'Top-tier brand'>"]
}}

For key_highlights: generate EXACTLY 2 to 3 concise bullet points (5 words or fewer each) capturing the single most attractive perk or the most critical requirement of the opportunity.

Return ONLY a valid JSON array of these objects. No markdown, no explanation, no code fences.
If no genuine opportunities are found, return an empty array: []

--- EMAIL TEXT START ---
{raw_emails}
--- EMAIL TEXT END ---
"""

    log.info("Sending request to Gemini for opportunity extraction…")

    try:
        response = current_client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
        )
        raw_text = response.text.strip()
        log.info(f"Gemini raw response (first 300 chars): {raw_text[:300]}")
    except Exception as e:
        log.error(f"Gemini API call failed: {e}")
        raise HTTPException(
            status_code=502,
            detail=f"AI extraction failed. Check your GEMINI_API_KEY. Error: {str(e)}"
        )

    # Strip accidental markdown code fences (```json ... ```) if present — use DOTALL for multiline
    raw_text = re.sub(r"^```(?:json)?\s*", "", raw_text, flags=re.DOTALL)
    raw_text = re.sub(r"\s*```$", "", raw_text, flags=re.DOTALL)
    raw_text = raw_text.strip()

    # Parse JSON
    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as e:
        log.error(f"Failed to parse Gemini JSON: {e}\nRaw: {raw_text}")
        raise HTTPException(
            status_code=422,
            detail=f"AI returned invalid JSON. Raw response: {raw_text[:500]}"
        )

    if not isinstance(data, list):
        # Sometimes Gemini wraps in an object — try to unwrap
        if isinstance(data, dict):
            for key in ("opportunities", "results", "items"):
                if key in data and isinstance(data[key], list):
                    data = data[key]
                    break
            else:
                raise HTTPException(
                    status_code=422,
                    detail="AI response was not a JSON array as expected."
                )
        else:
            raise HTTPException(
                status_code=422,
                detail="AI response was not a JSON array as expected."
            )

    # Validate each item with Pydantic, skip malformed ones
    opportunities: List[Opportunity] = []
    for item in data:
        try:
            opp = Opportunity(**item)
            if opp.is_genuine:
                opportunities.append(opp)
        except Exception as parse_err:
            log.warning(f"Skipping malformed opportunity item: {parse_err} | Item: {item}")

    log.info(f"Extracted {len(opportunities)} genuine opportunities.")
    return opportunities


# ──────────────────────────────────────────────────────────────────────────────
# STEP 2 — DETERMINISTIC SCORING ENGINE
# ──────────────────────────────────────────────────────────────────────────────
def score_opportunity(opp: Opportunity, profile: StudentProfile) -> Optional[RankedOpportunity]:
    """
    Score a single opportunity against the student profile.

    Scoring Rules:
      - CGPA below minimum  → disqualified (returns None)
      - Type matches preferred_type → +30 pts
      - Each matching skill  → +10 pts per skill (up to 50 pts)
      - Deadline < 7 days    → +15 pts (urgency bonus)
      - Deadline < 30 days   → +5 pts (soon bonus)

    Returns a RankedOpportunity (with score + explanation) or None if ineligible.
    """
    score = 0
    reasons: List[str] = []

    # ── Eligibility gate: CGPA check
    if opp.minimum_cgpa > profile.cgpa:
        log.info(
            f"'{opp.title}' disqualified: requires CGPA {opp.minimum_cgpa}, "
            f"student has {profile.cgpa}."
        )
        return None  # Drop ineligible opportunity

    # ── Type preference bonus
    if opp.type.lower() == profile.preferred_type.lower():
        score += 30
        reasons.append(f"matches preferred type ({profile.preferred_type})")

    # ── Skill overlap bonus
    student_skills_lower = {s.strip().lower() for s in profile.skills}
    matched_skills = [
        s for s in opp.required_skills
        if s.strip().lower() in student_skills_lower
    ]
    if matched_skills:
        skill_points = min(len(matched_skills) * 10, 50)  # cap at 50
        score += skill_points
        reasons.append(f"matches {len(matched_skills)} skill(s): {', '.join(matched_skills)}")

    # ── Urgency bonus
    if opp.deadline_days_away < 7:
        score += 15
        reasons.append("deadline is imminent (< 7 days)")
    elif opp.deadline_days_away < 30:
        score += 5
        reasons.append("deadline is soon (< 30 days)")

    # ── Build human-readable explanation
    if score >= 60:
        priority_label = "🔥 High priority"
    elif score >= 30:
        priority_label = "⚡ Medium priority"
    else:
        priority_label = "📌 Low priority"

    explanation = (
        f"{priority_label}: " + (", ".join(reasons) if reasons else "no specific match factors")
        + f". Score: {score}/100."
    )

    return RankedOpportunity(
        **opp.model_dump(),
        priority_score=score,
        explanation=explanation,
    )


def rank_opportunities(
    opportunities: List[Opportunity],
    profile: StudentProfile,
) -> List[RankedOpportunity]:
    """Score all opportunities, filter ineligible ones, and sort by priority_score desc."""
    scored = []
    for opp in opportunities:
        result = score_opportunity(opp, profile)
        if result is not None:
            scored.append(result)

    # Sort highest score first; use deadline_days_away (ascending) as tie-breaker
    scored.sort(key=lambda x: (-x.priority_score, x.deadline_days_away))
    log.info(f"Returning {len(scored)} ranked opportunities after eligibility filtering.")
    return scored


# ──────────────────────────────────────────────────────────────────────────────
# MAIN ENDPOINT — POST /analyze
# ──────────────────────────────────────────────────────────────────────────────
@app.post("/analyze", response_model=List[RankedOpportunity], tags=["Core"])
def analyze_inbox(request: AnalyzeRequest):
    """
    Main pipeline endpoint.

    Accepts:
        - student_profile: StudentProfile
        - raw_emails: str (pasted raw email text)

    Returns:
        Sorted list of RankedOpportunity objects (highest priority first).
    """
    log.info("=== /analyze request received ===")
    log.info(f"Student: {request.student_profile.degree} | CGPA: {request.student_profile.cgpa}")

    # Determine API key to use
    api_key = request.gemini_api_key or os.environ.get("GEMINI_API_KEY") or GEMINI_API_KEY_DEFAULT
    log.info(f"Using API Key starting with: {api_key[:4]}...")

    # Step 1: Extract opportunities with Gemini
    opportunities = extract_opportunities_with_llm(request.raw_emails, api_key)

    if not opportunities:
        log.info("No genuine opportunities extracted from emails.")
        return []

    # Step 2 & 3: Score, filter, explain, and sort
    ranked = rank_opportunities(opportunities, request.student_profile)

    return ranked


# ──────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
