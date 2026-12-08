import asyncio
import json

from jobfeed.api import app
from jobfeed.feed import load, search


def _call_asgi(path, query_string=b""):
    async def _run():
        scope = {
            "type": "http",
            "asgi": {"version": "3.0"},
            "http_version": "1.1",
            "method": "GET",
            "scheme": "http",
            "path": path,
            "raw_path": path.encode(),
            "query_string": query_string,
            "headers": [],
            "server": ("testserver", 80),
        }
        sent = []

        async def receive():
            return {"type": "http.request", "body": b"", "more_body": False}

        async def send(msg):
            sent.append(msg)

        await app(scope, receive, send)
        status = next(m["status"] for m in sent if m["type"] == "http.response.start")
        body = b"".join(m.get("body", b"") for m in sent if m["type"] == "http.response.body")
        return status, json.loads(body.decode())

    return asyncio.run(_run())


def test_search_filters_and_sorts_newest_first():
    jobs = load()
    results = search(jobs, city="Pune", role_contains="analyst")
    assert len(results) > 0
    assert all(j["city"] == "Pune" and "analyst" in j["title"].lower() for j in results)
    dates = [j["posted_on"] for j in results]
    assert dates == sorted(dates, reverse=True)


def test_search_normalizes_city_alias_and_fresher_flag():
    jobs = load()
    assert search(jobs, city="bangalore") == search(jobs, city="Bengaluru")
    assert len(search(jobs, fresher_only=False)) > len(search(jobs, fresher_only=True))


def test_get_jobs_endpoint():
    status, payload = _call_asgi("/jobs", b"city=Pune&q=analyst")
    assert status == 200
    assert payload == search(load(), city="Pune", role_contains="analyst")
