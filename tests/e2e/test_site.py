import pytest

playwright = pytest.importorskip("playwright.sync_api")


def test_home_page():
    with playwright.sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("http://127.0.0.1:8000/")
        assert "dsh-cloud-lab" in page.title()
        assert page.locator("h1").inner_text().strip()
        assert page.locator("table").count() == 1
        browser.close()
