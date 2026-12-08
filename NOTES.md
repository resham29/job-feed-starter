# Notes

- **What broke:** `min_years()` picked the last number (`nums[-1]`), so `"0-2 yrs"` and `"1-3 years"` resolved to `2` and `3` and were filtered out. `dedupe()` compared raw `company`, `title`, and `city` case-sensitively and ignored normalized city aliases and `?utm_*` tracking URLs.
- **What changed:** Updated `min_years()` in `jobfeed/feed.py` to use `min(...)` over extracted integers, and updated `dedupe()` to normalize case/whitespace, apply `normalize_city()`, and strip `?query` params (`split("?")[0]`) when comparing URLs.
- **Backend track:** Added `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py` sorted newest first, and exposed `GET /jobs` in `jobfeed/api.py` via FastAPI.
- **Threw away / skipped:** Removed the static frontend (`index.html`) per request to handle only the bug fix and backend track; kept `tests/test_feed.py` unedited.
