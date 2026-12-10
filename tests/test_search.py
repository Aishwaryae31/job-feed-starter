from jobfeed.feed import search


jobs = [
    {
        "company": "ABC",
        "title": "Data Analyst",
        "city": "Pune",
        "experience": "Fresher",
        "posted_on": "2026-11-20"
    },
    {
        "company": "XYZ",
        "title": "Backend Engineer",
        "city": "Mumbai",
        "experience": "2-3 years",
        "posted_on": "2026-11-25"
    },
    {
        "company": "PQR",
        "title": "Data Analyst Intern",
        "city": "Pune",
        "experience": "Internship",
        "posted_on": "2026-11-28"
    }
]


def test_search_by_city():
    result = search(jobs, city="Pune")
    assert all(job["city"] == "Pune" for job in result)


def test_search_by_role():
    result = search(jobs, role_contains="analyst")
    assert all("analyst" in job["title"].lower() for job in result)


def test_search_sorts_newest_first():
    result = search(jobs)
    dates = [job["posted_on"] for job in result]
    assert dates == sorted(dates, reverse=True)


def test_search_can_include_non_fresher_jobs():
    result = search(jobs, fresher_only=False)
    assert len(result) == 3