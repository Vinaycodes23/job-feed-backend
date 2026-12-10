# NOTES

Broke (3 failing tests): min_years() took the LAST number ("0-2 yrs" -> 2); city aliases and dedupe were case-sensitive.
Changed: min_years() now takes the smallest number; normalize_city() and dedupe() lowercase before comparing.
Added: search(jobs, city, role_contains, fresher_only) in jobfeed/feed.py; GET /jobs endpoint in jobfeed/server.py (stdlib only).
Discarded: nothing. Test files untouched.
Not done: no deployed URL, no frontend track, no hidden-test run beyond the 3 visible tests.
