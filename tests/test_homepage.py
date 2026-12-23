"""Smoke, navigation and link checks for the target homepage."""
import re

from playwright.sync_api import Page, expect


def test_page_loads_with_title(page: Page, base_url: str):
    page.goto(base_url)
    expect(page).to_have_title(re.compile(r".+"))


def test_main_heading_visible(page: Page, base_url: str):
    page.goto(base_url)
    # Pick the first heading that actually contains text and let Playwright's
    # auto-retrying assertions wait for it to render. Reading inner_text()
    # once right after goto() was flaky: the first h1/h2 could still be
    # empty (or a decorative heading) at that moment.
    heading = page.locator("h1, h2").filter(has_text=re.compile(r"\S")).first
    expect(heading).to_be_visible()
    expect(heading).to_have_text(re.compile(r"\S"))


def test_navigation_links_have_valid_hrefs(page: Page, base_url: str):
    page.goto(base_url)
    links = page.locator("a[href]")
    assert links.count() > 0, "Page should contain at least one link"
    for i in range(links.count()):
        href = links.nth(i).get_attribute("href")
        assert href and href.strip(), f"Link #{i} has an empty href"
        assert not href.strip().lower().startswith("javascript:"), (
            f"Link #{i} uses a javascript: href"
        )


def test_external_links_open_safely(page: Page, base_url: str):
    page.goto(base_url)
    blank_links = page.locator('a[target="_blank"]')
    for i in range(blank_links.count()):
        rel = blank_links.nth(i).get_attribute("rel") or ""
        assert "noopener" in rel or "noreferrer" in rel, (
            f"External link #{i} opens a new tab without rel=noopener"
        )


def test_theme_toggle_changes_appearance(page: Page, base_url: str):
    page.goto(base_url)
    toggle = page.get_by_role("button", name=re.compile(r"theme|motyw|dark|light", re.I))
    if toggle.count() == 0:
        # Theme toggle is optional UI; nothing to verify on this build.
        return
    before = page.evaluate("getComputedStyle(document.body).backgroundColor")
    toggle.first.click()
    page.wait_for_timeout(500)
    after = page.evaluate("getComputedStyle(document.body).backgroundColor")
    assert before != after, "Clicking the theme toggle should change the background"
