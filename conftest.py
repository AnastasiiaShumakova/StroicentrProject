# -*- coding: utf-8 -*-
import pytest
import allure
from playwright.sync_api import Browser, Page, Playwright, sync_playwright

from core.config import settings
from core.logging_config import configure_logging

@pytest.fixture(scope="session", autouse=True)
def logging_setup():
    configure_logging()

@pytest.fixture(scope="session")
def playwright_instance() -> Playwright:
    with sync_playwright() as playwright:
        yield playwright

@pytest.fixture(scope="session")
def browser(playwright_instance: Playwright) -> Browser:
    browser_type = getattr(playwright_instance, settings.browser)
    instance = browser_type.launch(headless=settings.headless)
    yield instance
    instance.close()

@pytest.fixture()
def page(browser: Browser) -> Page:
    context = browser.new_context()
    page = context.new_page()
    page.set_default_timeout(settings.timeout_ms)
    yield page
    # Если тест упал, делаем скриншот и прикрепляем в Allure
    if hasattr(page, "_playwright_test_failed") and page._playwright_test_failed:
        try:
            allure.attach(
                page.screenshot(),
                name="Screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            allure.attach(
                f"Не удалось сделать скриншот: {e}",
                name="Screenshot_Error",
                attachment_type=allure.attachment_type.TEXT
            )
    context.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Этот хук позволяет узнать статус теста и передать его в фикстуру page
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        page = item.funcargs.get("page")
        if page:
            page._playwright_test_failed = True