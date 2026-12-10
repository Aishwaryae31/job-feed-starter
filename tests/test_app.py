from app import app


def test_jobs_endpoint_returns_json():
    client = app.test_client()

    response = client.get("/jobs")

    assert response.status_code == 200
    assert response.is_json


def test_jobs_endpoint_filters_by_city():
    client = app.test_client()

    response = client.get("/jobs?city=Pune")

    assert response.status_code == 200

    jobs = response.get_json()

    assert all(job["city"] == "Pune" for job in jobs)


def test_jobs_endpoint_filters_by_role():
    client = app.test_client()

    response = client.get("/jobs?q=analyst")

    assert response.status_code == 200

    jobs = response.get_json()

    assert all(
        "analyst" in job["title"].lower()
        for job in jobs
    )