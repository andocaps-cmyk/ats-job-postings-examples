import os
from decimal import Decimal
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run_input = {
    "query": "data engineer|data scientist|analytics engineer",
    "countries": ["FR", "DE"],
    "remoteOnly": True,
    "postedAfter": "14d",
    "maxResults": 100,
    "includeDescription": False,
}
run = client.actor("andocaps/ats-job-postings").call(run_input=run_input, max_total_charge_usd=Decimal("0.15"))
if run is None:
    raise SystemExit("The Actor run did not finish.")
for job in client.dataset(run.default_dataset_id).iterate_items():
    if job.get("record_type") == "job":
        # company_name is null when the ATS does not expose it (Lever, Ashby): fall back to the board id.
        company = job.get("company_name") or job.get("company_slug") or "?"
        print(job["posted_at"], company, "|", job["title"], "|", job["location"], "|", job["url"])
