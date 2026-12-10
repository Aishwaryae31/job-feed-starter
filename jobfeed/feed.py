"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""

import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai"
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = city.strip().casefold()
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Return the smallest number of years a post accepts."""
    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)

    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicate posts, ignoring case differences."""
    seen = set()
    out = []

    for j in jobs:
        key = (
            j["company"].strip().casefold(),
            j["title"].strip().casefold(),
            j["city"].strip().casefold()
        )

        if key not in seen:
            seen.add(key)
            out.append(j)

    return out


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Search jobs by city and role, returning newest jobs first."""

    # Normalize cities and remove duplicates
    cleaned_jobs = [
        dict(job, city=normalize_city(job["city"]))
        for job in dedupe(jobs)
    ]

    # Filter fresher jobs by default
    if fresher_only:
        cleaned_jobs = [
            job for job in cleaned_jobs if is_fresher(job)
        ]

    # Filter by city
    if city:
        target_city = normalize_city(city)
        cleaned_jobs = [
            job for job in cleaned_jobs
            if job["city"].casefold() == target_city.casefold()
        ]

    # Search by job title
    if role_contains:
        keyword = role_contains.casefold()
        cleaned_jobs = [
            job for job in cleaned_jobs
            if keyword in job.get("title", "").casefold()
        ]

    # Sort newest first
    cleaned_jobs.sort(
        key=lambda job: job.get("posted_on", ""),
        reverse=True
    )

    return cleaned_jobs