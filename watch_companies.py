import os
from decimal import Decimal
from apify_client import ApifyClient

# The first run returns (and charges) every job that matches; later runs with the
# same watchId return only the jobs that are new since the previous run, plus the
# jobs that closed (free). maxJobsPerCompany bounds the first run: 3 x 50 jobs max.
client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = {
    "companies": ["https://boards.greenhouse.io/gitlab", "lever:leverdemo", "https://jobs.ashbyhq.com/linear"],
    "onlyNewSinceLastRun": True,
    "watchId": "example-watch",
    "maxJobsPerCompany": 50,
    "includeDescription": False,
}
run = client.actor("andocaps/ats-job-postings").call(run_input=run_input, max_total_charge_usd=Decimal("0.25"))
if run is None:
    raise SystemExit("The Actor run did not finish.")
for job in client.dataset(run.default_dataset_id).iterate_items():
    if job.get("record_type") == "job":
        print(job["status"], job["company_slug"], "|", job["title"], "|", job["url"])
