import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
ACCESS_LOG_PATH = Path("/app/access.log")

REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def _expected_summary():
    """Independently compute the expected report from access.log."""
    paths = Counter()
    ips = set()
    total = 0

    with open(ACCESS_LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = REQUEST_RE.search(line)
            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found"

    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_is_valid_json_with_required_keys():
    """Verify report.json exists, is valid JSON, and contains all required keys."""
    report = _load_report()

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_total_requests():
    """Verify total_requests matches the log."""
    expected = _expected_summary()
    report = _load_report()

    assert report["total_requests"] == expected["total_requests"]


def test_unique_ips():
    """Verify unique_ips matches the log."""
    expected = _expected_summary()
    report = _load_report()

    assert report["unique_ips"] == expected["unique_ips"]


def test_top_path():
    """Verify top_path matches the log."""
    expected = _expected_summary()
    report = _load_report()

    assert report["top_path"] == expected["top_path"]from pathlib import Path


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"
