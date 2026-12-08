"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "jobs.json"

def load(path=DATA_FILE):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip()
    return CITY_ALIASES.get(c.casefold(), c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

def dedupe(jobs):
    """Remove duplicate posts, ignoring case and URL tracking parameters."""
    seen, out = set(), []

    for j in jobs:
        company = j["company"].casefold()
        title = j["title"].casefold()
        city = j["city"].casefold()

        url = j.get("url", "")
        if url:
            parts = urlsplit(url)
            query = [
                (key, value)
                for key, value in parse_qsl(parts.query)
                if not key.casefold().startswith("utm_")
                and key.casefold() not in {"gclid", "fbclid"}
            ]
            canonical_url = urlunsplit((
                parts.scheme.casefold(),
                parts.netloc.casefold(),
                parts.path,
                urlencode(sorted(query)),
                ""
            ))
        else:
            canonical_url = ""

        key = (company, title, city, canonical_url)

        if key not in seen:
            seen.add(key)
            out.append(j)

    return out

def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search jobs by city and role, optionally limiting results to freshers."""
    results = [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if not fresher_only or is_fresher(j)
    ]

    if city:
        target_city = normalize_city(city).casefold()
        results = [
            j for j in results
            if j["city"].casefold() == target_city
        ]

    if role_contains:
        query = role_contains.strip().casefold()
        results = [
            j for j in results
            if query in j["title"].casefold()
        ]

    return sorted(
        results,
        key=lambda j: j.get("posted_on", ""),
        reverse=True
    )
