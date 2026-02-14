from playwright.sync_api import sync_playwright


BASE_URL = "http://webapp:8000"


def test_validnumber():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.fill("#numberInput", "1234")
        page.click("#ValidateButton")
        page.wait_for_timeout(1000)
        assert page.inner_text("#result") == "Número válido"
        browser.close()


def test_invalidnumber():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.fill("#numberInput", "1123")
        page.click("#ValidateButton")
        page.wait_for_timeout(1000)
        assert page.inner_text("#result") == "Número inválido"
        browser.close()


def test_invalid_letters():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.fill("#numberInput", "12ab")
        page.click("#ValidateButton")
        page.wait_for_timeout(1000)
        assert page.inner_text("#result") == "Número inválido"
        browser.close()


def test_invalid_short_number():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL)
        page.fill("#numberInput", "123")
        page.click("#ValidateButton")
        page.wait_for_timeout(1000)
        assert page.inner_text("#result") == "Número inválido"
        browser.close()
