import json
from pathlib import Path


def test_report_exists():
    """Verifies success criterion 1: report.json exists at /app/report.json."""
    assert Path("/app/report.json").exists(), "report.json not found"


def test_total_requests():
    """Verifies success criterion 2: total_requests is correct."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6


def test_unique_ips():
    """Verifies success criterion 3: unique_ips is correct."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3


def test_top_path():
    """Verifies success criterion 4: top_path is correct."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html"