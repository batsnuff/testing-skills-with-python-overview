# Testing Skills — Python + Playwright 🐍🎭

End-to-end UI tests in **Python** with **Playwright** and **pytest**, written against my own live site ([Miloverse homepage](https://batsnuff.github.io/homepage/)) and runnable against any base URL.

![Playwright tests](https://github.com/batsnuff/testing-skills-with-python-overview/actions/workflows/playwright.yml/badge.svg)

## 🧪 What is tested

- Page loads and has a non-empty title
- Main heading / hero content is visible
- Navigation links are present and point to valid URLs (no empty `href`)
- External links open safely (`target="_blank"` links carry `rel` protection where applicable)
- Theme toggle, when present, changes the page appearance
- Page works at a mobile viewport (no horizontal scroll)

Tests are written defensively: optional UI elements (e.g. theme toggle) are checked only when present, so the suite stays green across redesigns while still catching real regressions.

## 🚀 Run locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest -v
```

Test a different site:

```bash
BASE_URL=https://example.com pytest -v
```

## 🤖 CI

GitHub Actions (`.github/workflows/playwright.yml`) runs the suite on every push and pull request and uploads the Playwright trace/report on failure.

## 📁 Structure

```
tests/
  conftest.py          # base_url fixture (BASE_URL env, default: homepage)
  test_homepage.py     # smoke + navigation + links
  test_responsive.py   # mobile viewport checks
requirements.txt
.github/workflows/playwright.yml
```

## 🔭 Next steps

- [ ] Page Object Model for the homepage sections
- [ ] Visual regression snapshots
- [ ] API tests with `requests` next to the UI tests
