from flask import Flask, request, jsonify
from jobfeed.feed import load, search

app = Flask(__name__)


@app.route("/jobs", methods=["GET"])
def get_jobs():
    city = request.args.get("city")
    role = request.args.get("q")

    jobs = load("data/jobs.json")

    results = search(
        jobs,
        city=city,
        role_contains=role,
        fresher_only=True
    )

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)