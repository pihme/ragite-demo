"""Unit tests for the download, cache-path and model-name checks in scripts/build-demo-db."""

import importlib.machinery
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
_loader = importlib.machinery.SourceFileLoader("build_demo_db_checks", str(ROOT / "scripts" / "build-demo-db"))
_spec = importlib.util.spec_from_loader("build_demo_db_checks", _loader)
build = importlib.util.module_from_spec(_spec)
_loader.exec_module(build)


@pytest.mark.parametrize("url", [
    "https://github.com/pihme/ragite/releases/download/x/libragite.so",
    "https://raw.githubusercontent.com/pihme/ragite/abc/README.md",
    "https://sqlite.org/2026/sqlite-doc.zip",
    "https://de.wikipedia.org/w/api.php?action=parse",
])
def test_known_https_urls_pass(url):
    assert build.check_url(url) == url


@pytest.mark.parametrize("url", [
    "http://sqlite.org/x.zip",
    "file:///etc/passwd",
    "https://example.com/x",
    "https://evilsqlite.org/x",
    "https://evil.com/?.wikipedia.org",
])
def test_other_urls_are_refused(url):
    with pytest.raises(SystemExit):
        build.check_url(url)


@pytest.mark.parametrize("url", [
    "https://github.com/pihme/ragite/releases/download/x/../../etc/passwd",
    "https://raw.githubusercontent.com/pihme/ragite/%2e%2e/%2e%2e/README.md",
    "https://sqlite.org/2026/..%2f..%2fsecret",
    "https://sqlite.org/2026/./sqlite-doc.zip",
    "https://en.wikipedia.org/w/api.php/..",
    "https://github.com/pihme/ragite/releases/download/x/..%5c..%5csecret",
])
def test_path_traversal_is_refused(url):
    with pytest.raises(SystemExit):
        build.check_url(url)


def test_fetch_refuses_before_any_request():
    with pytest.raises(SystemExit):
        build.fetch("http://example.com/")


class _FakeRequest:
    def __init__(self, full_url):
        self.full_url = full_url
        self.headers = {}
        self.origin_req_host = None

    def get_method(self):
        return "GET"


def test_redirect_to_allowed_host_is_followed():
    handler = build._ValidatedRedirectHandler()
    new = handler.redirect_request(
        _FakeRequest("https://github.com/pihme/ragite/releases/download/x/libragite.so"),
        None, 302, "Found", {}, "https://release-assets.githubusercontent.com/a/b",
    )
    assert new.full_url == "https://release-assets.githubusercontent.com/a/b"


def test_redirect_to_other_host_is_refused():
    handler = build._ValidatedRedirectHandler()
    with pytest.raises(SystemExit):
        handler.redirect_request(
            _FakeRequest("https://github.com/pihme/ragite/x"),
            None, 302, "Found", {}, "https://evil.example.com/x",
        )


def test_inside_keeps_paths_in_the_cache(tmp_path):
    assert build.inside(tmp_path, "ragite", "abc", "docs/guide.md") == tmp_path / "ragite" / "abc" / "docs" / "guide.md"
    with pytest.raises(SystemExit):
        build.inside(tmp_path, "ragite", "abc", "../../../etc/passwd")
    with pytest.raises(SystemExit):
        build.inside(tmp_path, "/etc/passwd")


def test_model_name_check():
    name = "potion-multilingual-128M@73908c3438cf03b6a01bcb9611d62b23d0726f08"
    assert build.check_model(name) == name
    for bad in ("x') ; DROP TABLE docs; --", "a b", ""):
        with pytest.raises(SystemExit):
            build.check_model(bad)
