"""Responsive checks at a mobile viewport."""
from playwright.sync_api import Page


def test_no_horizontal_scroll_on_mobile(page: Page, base_url: str):
    page.set_viewport_size({"width": 375, "height": 812})  # iPhone-ish
    page.goto(base_url)
    overflow = page.evaluate(
        "document.documentElement.scrollWidth - document.documentElement.clientWidth"
    )
    assert overflow <= 1, f"Horizontal overflow of {overflow}px on mobile viewport"


def test_content_visible_on_mobile(page: Page, base_url: str):
    page.set_viewport_size({"width": 375, "height": 812})
    page.goto(base_url)
    body_text = page.locator("body").inner_text().strip()
    assert len(body_text) > 50, "Page should render meaningful content on mobile"
