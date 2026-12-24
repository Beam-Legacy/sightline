"""Try red-flag phrases locally before changing the live archive rules."""

import argparse

import httpx

from sightline.filter import apply_filter


def preview(phrases: list[str]) -> None:
    response = httpx.get(
        "https://api.thejobsapi.com/v1/demo/jobs",
        params={"remote": "true", "limit": 100},
        timeout=15,
    )
    response.raise_for_status()
    page = response.json()
    print(f"Checking one page of remote jobs from a sample of {page['sample']['size']} US jobs")
    checked = archived = 0
    for job in page["jobs"]:
        description = job.get("description_text")
        if job.get("remote") is not True or not description:
            continue
        status, reason = apply_filter({"remote_flag": "true", "jd_text": description}, phrases)
        checked += 1
        if status == "archived":
            archived += 1
            print(f"{reason} | {job['title']} | {job['url']}")
    print(f"{archived} of {checked} descriptions would be archived")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phrases", nargs="+", help="Quote each multi-word phrase")
    args = parser.parse_args()
    phrases = [phrase.strip() for phrase in args.phrases if phrase.strip()]
    if not phrases:
        parser.error("Give at least one nonempty phrase")
    try:
        preview(phrases)
    except (httpx.HTTPError, KeyError, ValueError) as exc:
        parser.exit(1, f"Could not check the US sample: {exc}\n")
