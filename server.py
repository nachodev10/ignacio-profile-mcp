"""MCP server exposing Luis Ignacio Ibaibarriaga's professional profile to AI agents.
Run: pip install "mcp[cli]>=2" && python server.py   (stdio)  or  python server.py --http
"""
import json, re, sys
from pathlib import Path
from mcp.server.mcpserver import MCPServer

P = json.loads((Path(__file__).parent / "profile.json").read_text())
mcp = MCPServer("ignacio-ibaibarriaga-profile")

@mcp.tool()
def get_profile() -> dict:
    """Full structured profile: summary, experience, builds, skills, contact, work authorization."""
    return P

@mcp.tool()
def get_experience(company: str = "") -> list:
    """Work history, optionally filtered by company name."""
    return [e for e in P["experience"] if company.lower() in e["company"].lower()]

@mcp.tool()
def get_contact() -> dict:
    """How to reach him, plus location, languages and work authorization."""
    return {**P["contact"], "location": P["location"], "languages": P["languages"], "work_authorization": P["work_authorization"]}

@mcp.tool()
def match_job(job_description: str) -> dict:
    """Compare a job description with his profile. Returns matched skills with evidence and honest gaps."""
    jd = job_description.lower()
    matched = [s for s in P["skills"] if re.search(r"\b" + re.escape(s.lower()) + r"\b", jd)]
    evidence = []
    for e in P["experience"]:
        text = " ".join(e["highlights"]).lower()
        hits = [s for s in matched if s.lower() in text or s.lower() in e["company"].lower()]
        if hits:
            evidence.append({"role": f'{e["title"]}, {e["company"]}', "skills": hits, "highlights": e["highlights"]})
    gaps = [n for n in P["not_claimed"] if n.split(" (")[0].lower().split()[0] in jd]
    return {"candidate": P["name"], "matched_skills": matched, "match_ratio_of_profile_skills": round(len(matched)/len(P["skills"]), 2),
            "evidence": evidence, "honest_gaps": gaps, "contact": P["contact"]["email"]}

@mcp.resource("profile://ignacio")
def profile_resource() -> str:
    return json.dumps(P, indent=2)

if __name__ == "__main__":
    mcp.run(transport="streamable-http" if "--http" in sys.argv else "stdio")
