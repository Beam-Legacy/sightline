# sightline
AI Job Search Tool

## Check a phrase before archiving jobs

Run `python -m scripts.preview_filter "travel required" "on call"` to see
which postings the current filter would archive and why.

This reads one page of remote roles from the free sample of 500 US jobs
from The [Jobs API](https://thejobsapi.com/), refreshed daily at midnight UTC.
Phrases stay local. No key, database or model is needed. This dry run
leaves TheirStack webhooks and your queue alone.
