import httpx
import pytest
import respx

from scripts.preview_filter import preview


@respx.mock
def test_shows_what_would_be_archived_without_sending_phrases(capsys):
    url = "https://api.thejobsapi.com/v1/demo/jobs?remote=true&limit=100"
    job = {"title": "Planner", "url": "https://example.org/1", "remote": True}
    request = respx.get(url).respond(json={
        "sample": {"size": 500},
        "jobs": [
            {**job, "description_text": "Some TRAVEL required"},
            {**job, "description_text": "Flexible hours"},
            {**job, "description_text": None},
        ],
    })
    preview(["travel required"])
    assert len(request.calls) == 1
    assert "authorization" not in request.calls[0].request.headers
    output = capsys.readouterr().out
    assert "travel required | Planner | https://example.org/1" in output
    assert "1 of 2 descriptions" in output


@respx.mock
def test_request_failure_is_not_reported_as_zero_matches():
    respx.get("https://api.thejobsapi.com/v1/demo/jobs").respond(status_code=429)
    with pytest.raises(httpx.HTTPStatusError):
        preview(["travel"])
