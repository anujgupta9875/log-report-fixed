import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created"
    return json.loads(REPORT_PATH.read_text())


def test_total_requests():
    """Verifies success criterion 1: Count the total number of requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verifies success criterion 2: Count the number of unique client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Verifies success criterion 3: Identify the most frequently requested request path."""
    report = load_report()
    assert report["top_path"] == "/index.html"


def test_valid_json_object():
    """Verifies success criteria 4 and 5: Write a valid JSON object to /app/report.json."""
    report = load_report()
    assert isinstance(report, dict)