import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def load_report():
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_report_is_valid_json_object_with_exact_keys():
    """Success criterion 1: the report is valid JSON with exactly the required keys."""
    report = load_report()
    assert isinstance(report, dict)
    assert set(report) == EXPECTED_KEYS


def test_request_and_unique_ip_counts_are_correct():
    """Success criterion 2: total requests and distinct client IP counts are exact."""
    report = load_report()
    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3


def test_top_path_is_correct():
    """Success criterion 3: top_path is the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"
