import json
from pathlib import Path


def load_report():
    """Load the generated report."""
    report = Path("/app/report.json")
    assert report.exists(), "report.json was not created"
    return json.loads(report.read_text())


def test_total_requests():
    """Success criterion 1: Count the total number of requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: Count the number of unique client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: Determine the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"


def test_output_is_valid_json():
    """Success criterion 4: Write the report as valid JSON to /app/report.json."""
    report = load_report()
    assert isinstance(report, dict)