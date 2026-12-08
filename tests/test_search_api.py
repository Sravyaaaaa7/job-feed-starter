
import json
import threading
from urllib.request import urlopen
from http.server import HTTPServer

from jobfeed.feed import search
from jobfeed.api import JobFeedHandler


def sample_jobs():
    return [
        {
            "id": "J1",
            "title": "Data Analyst",
            "company": "Acme",
            "city": "Pune",
            "experience": "0-2 yrs",
            "posted_on": "2026-11-13",
            "url": "https://example.com/1"
        },
        {
            "id": "J2",
            "title": "Data Analyst",
            "company": "Beta",
            "city": "Pune",
            "experience": "2+ years",
            "posted_on": "2026-11-20",
            "url": "https://example.com/2"
        },
        {
            "id": "J3",
            "title": "Python Developer",
            "company": "Gamma",
            "city": "Hyderabad",
            "experience": "Fresher",
            "posted_on": "2026-11-25",
            "url": "https://example.com/3"
        }
    ]


def test_search_filters_city_and_role():
    results = search(
        sample_jobs(),
        city="pune",
        role_contains="analyst"
    )

    assert len(results) == 1
    assert results[0]["id"] == "J1"


def test_search_can_include_non_fresher_jobs():
    results = search(
        sample_jobs(),
        city="Pune",
        role_contains="analyst",
        fresher_only=False
    )

    assert len(results) == 2


def test_search_sorts_newest_first():
    results = search(sample_jobs(), fresher_only=False)

    dates = [job["posted_on"] for job in results]
    assert dates == sorted(dates, reverse=True)


def test_api_returns_json(monkeypatch):
    import jobfeed.api as api

    monkeypatch.setattr(api, "load", sample_jobs)

    server = HTTPServer(("127.0.0.1", 0), JobFeedHandler)
    thread = threading.Thread(
        target=server.serve_forever,
        daemon=True
    )
    thread.start()

    try:
        url = (
            f"http://127.0.0.1:{server.server_port}"
            "/jobs?city=Pune&q=analyst"
        )

        with urlopen(url) as response:
            data = json.loads(response.read())

        assert len(data) == 1
        assert data[0]["title"] == "Data Analyst"

    finally:
        server.shutdown()
        server.server_close()
        thread.join()
