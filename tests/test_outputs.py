import json
from pathlib import Path

REPORT = Path("/app/report.json")

def test_report_exists_and_valid_json():
    """Criterion: produce a JSON report saved to /app/report.json."""
    assert REPORT.exists(), "report.json not found"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json is not a JSON object"

def test_total_requests():
    """Criterion: total_requests is the total number of log entries (integer)."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == 6, f"expected 6, got {data.get('total_requests')}"

def test_unique_ips():
    """Criterion: unique_ips is the number of distinct client IP addresses (integer)."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == 3, f"expected 3, got {data.get('unique_ips')}"

def test_top_path():
    """Criterion: top_path is the request path that appears most often (string)."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == "/index.html", f"expected /index.html, got {data.get('top_path')}"

def test_no_extra_keys():
    """Criterion: do not add extra keys."""
    data = json.loads(REPORT.read_text())
    allowed = {"total_requests", "unique_ips", "top_path"}
    extra = set(data.keys()) - allowed
    assert not extra, f"unexpected keys: {extra}"
