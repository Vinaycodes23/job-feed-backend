# job-feed-backend

Fresher job feed built on the hiring-task starter. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

- Run the tests: `pip install pytest && pytest -q` (all 3 pass).
- Run the endpoint: `python3 -m jobfeed.server` (set `PORT`, default 8000), then open `/jobs?city=Pune&q=analyst`.
- Filters: `city`, `q` (title contains), `fresher_only` (default true, set `false` to include all experience levels).

See `NOTES.md` for what was fixed and `ISSUE.md` for the original task.
