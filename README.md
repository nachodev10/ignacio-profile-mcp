# ignacio-profile-mcp

An MCP server that lets AI agents (recruiting agents, sourcing tools, Claude, ChatGPT) read my professional profile and check it against a job description.

**Luis Ignacio Ibaibarriaga** · Enterprise sales, partnerships and GTM in travel technology, fintech and AI · Santiago, Chile · Spanish (native), English (fluent)
i.ibaibarriaga@gmail.com · [LinkedIn](https://linkedin.com/in/ibaibarriaga)

## Tools
- `get_profile`: full structured profile
- `get_experience(company)`: work history
- `get_contact`: contact, location, languages, work authorization
- `match_job(job_description)`: matched skills with evidence from real roles, plus honest gaps

All data lives in `profile.json`. Nothing is invented; items I do not claim are listed under `not_claimed`.

## Run
```bash
pip install "mcp[cli]>=2"
python server.py          # stdio
python server.py --http   # streamable HTTP
```

Claude Desktop config:
```json
{"mcpServers": {"ignacio": {"command": "python", "args": ["/path/to/server.py"]}}}
```

Also readable without MCP: [`llms.txt`](llms.txt).
