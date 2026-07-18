from pathlib import Path
import json


def test_report_exists():
    """1. The file `/app/report.json` is created."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_total_requests():
    """2. The report correctly identifies the total number of requests as `total_requests`."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, "Incorrect total_requests"


def test_unique_ips():
    """3. The report correctly identifies the number of unique client IPs as `unique_ips`."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, "Incorrect unique_ips"


def test_top_path():
    """4. The report correctly identifies the most popular path as `top_path`."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", "Incorrect top_path"
