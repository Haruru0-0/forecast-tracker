import pytest
import requests

from ftracker import sources
from ftracker.series import SourceError


class _Ok:
    def raise_for_status(self):
        pass

    def json(self):
        return {"ok": True}


def _flaky(monkeypatch, failures):
    seen = {"timeouts": [], "waits": []}

    def fake_get(url, params=None, headers=None, timeout=None):
        seen["timeouts"].append(timeout)
        if len(seen["timeouts"]) <= failures:
            raise requests.ReadTimeout("read timed out")
        return _Ok()

    monkeypatch.setattr(sources.requests, "get", fake_get)
    monkeypatch.setattr(sources, "_sleep", seen["waits"].append)
    return seen


def test_get_json_rides_out_four_timeouts_with_growing_waits(monkeypatch):
    seen = _flaky(monkeypatch, failures=4)
    assert sources.get_json("https://example.test/x") == {"ok": True}
    assert seen["timeouts"] == [60] * 5
    assert seen["waits"] == [5, 10, 20, 40]


def test_get_json_gives_up_after_five_attempts(monkeypatch):
    seen = _flaky(monkeypatch, failures=99)
    with pytest.raises(SourceError, match="after 5 attempts"):
        sources.get_json("https://example.test/x")
    assert len(seen["timeouts"]) == 5
