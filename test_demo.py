from playwright.sync_api import Page, expect


def test_demo(page: Page):
    page.goto("https://playwright.dev/python/docs/chrome-extensions")
    a= page.ur
    expect(page).to_have_url("https://playwright.dev/python/docs/chrome-extensions")


def test_Checktile(page: Page):
    page.goto("https://playwright.dev/python/docs/chrome-extensions")
    expect(page).to_have_title("Chrome extensions | Playwright Python")
