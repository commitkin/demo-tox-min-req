"""Report imports after the original tests without populating the marker cache."""
import hashlib
import importlib.metadata
import json
import os
import sys
from pathlib import Path


def pytest_sessionstart(session):
    # Re-enter the same runner before collection with reproducible set iteration.
    # Otherwise identical missing-pandas failures can print different key orders.
    if sys.argv == ["/suite.py", "run-tests"] and os.environ.get("PYTHONHASHSEED") != "42":
        os.environ["PYTHONHASHSEED"] = "42"
        os.execv(sys.executable, [sys.executable, *sys.argv])


def pytest_terminal_summary(terminalreporter):
    import packaging.markers
    import packaging.requirements
    from tox_min_req import _parse_dependencies as parser

    dist = importlib.metadata.distribution("packaging")
    log = terminalreporter.write_line
    log(f"packaging {dist.version} wheel sha256=" +
        json.loads(dist.read_text("direct_url.json"))["archive_info"]["hashes"]["sha256"])
    for module in (packaging, packaging.requirements, packaging.markers, parser):
        path = Path(module.__file__)
        log(f"{path} sha256={hashlib.sha256(path.read_bytes()).hexdigest()}")
    log(f"parser.Requirement is packaging.requirements.Requirement: {parser.Requirement is packaging.requirements.Requirement}")
    log(f"packaging.requirements.Marker is packaging.markers.Marker: {packaging.requirements.Marker is packaging.markers.Marker}")
    log(f"Other loaded packaging modules: {sorted(k for k in sys.modules if k.endswith('.packaging'))}")
    log(f"Entry-point plugins: {terminalreporter.config.pluginmanager.list_plugin_distinfo()}")
    for path in map(Path, ["tests/test_parsing_files.py", "tests/data/setup.cfg", "tests/data/pyproject.toml"]):
        log(f"{path} sha256={hashlib.sha256(path.read_bytes()).hexdigest()}")
