# ATS job postings: examples (Greenhouse, Lever, Ashby, SmartRecruiters, Workable)

Small, runnable examples for the Apify Actor andocaps/ats-job-postings, which returns job postings from the public job-board APIs of Greenhouse, Lever, Ashby, SmartRecruiters and Workable in one schema.

Actor page: https://apify.com/andocaps/ats-job-postings
Disclosure: I maintain this Actor. It is paid per job returned ($0.0015 per job); empty results, unknown companies and errors are free. Apify's free plan monthly credit covers several thousand jobs.

## What is in this repository

- search_jobs.py: find remote or hybrid data roles in France or Germany posted in the last 14 days, across the Actor's index of company boards, without a company list. The country filter uses the ATS country field, which Greenhouse does not provide, so Greenhouse jobs are not matched by it (see Limits).
- watch_companies.py: run once a day; from the second run on, you get only the postings that are new since the previous run (and the ones that closed, free). The first run returns and charges every matching job, capped here at 50 per company.
- mcp_config.json: use the Actor as a tool through the Apify MCP server, from MCP clients that accept a remote server URL.

## Run the Python examples

    pip install apify-client==3.5.1   # Python 3.11 or later
    export APIFY_TOKEN=...   # your own token, from Apify Console > Settings > Integrations
    python search_jobs.py

Each script sets a maximum total charge for its run (max_total_charge_usd), so a run cannot cost more than that amount.

## Use it from an MCP client

Point your client at:

    https://mcp.apify.com?tools=andocaps/ats-job-postings

The tool is exposed as andocaps--ats-job-postings. Prefer OAuth sign-in; never commit a config that contains your token.

## Output

One row per job: title, department, location, workplace_type (remote / hybrid / on_site / unknown), employment_type (unknown when the ATS does not publish it), posted_at, salary when the ATS publishes it, url, apply_url, global_id (stable across runs). No recruiter or candidate data.

## Limits

Only these five ATS are read (not LinkedIn, Indeed, Workday). The search index covers the boards it has discovered, not every customer of these ATS. Greenhouse jobs carry no country field, so a country filter only matches them through location keywords. Workable is best effort (it rate-limits datacenter IPs).

## Issues

Open an issue on the Actor page (Issues tab) with the careers URL that did not work.
