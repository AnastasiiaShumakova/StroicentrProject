import pytest
import allure
from core.config import settings
from ui.auth_page import AuthPage

# Теперь возвращаем пароли в кейсы, так как сайт их требует
CASES = [
    pytest.param("", settings.auth_password, "empty_identifier", id="AUTH-NEG-01-empty-identifier"),
    pytest.param(settings.auth_login, "", "empty_password", id="AUTH-NEG-02-empty-password"),
    pytest.param("invalid-format", settings.auth_password, "invalid_format", id="AUTH-NEG-03-invalid-format"),
    pytest.param("unknown@example.com", "WrongPassword123!", "unknown_account", id="AUTH-NEG-04-unknown-account"),
    pytest.param(settings.auth_login, "WrongPassword123!", "wrong_password", id="AUTH-NEG-05-wrong-password"),
]


@allure.feature("Авторизация")
@allure.story("Негативные проверки")
@pytest.mark.parametrize("identifier,password,error_class", CASES)
def test_authorization_negative(page, identifier, password, error_class):
    auth = AuthPage(page)
    page.goto(settings.base_url)
    auth.open_form()

    auth.login(identifier, password)

    # Ждем 2 секунды, чтобы сайт успел отреагировать (показать плашку, подсветить поле и т.д.)
    page.wait_for_timeout(2000)

    # Проверяем наличие ЛЮБОГО признака ошибки:
    error_alert = page.locator(".alert-danger").first
    invalid_input = page.locator("input:invalid").first
    error_text = page.locator("text=/Неверный логин/i").first

    has_error = (
            (error_alert.count() > 0 and error_alert.is_visible()) or
            (invalid_input.count() > 0) or
            (error_text.count() > 0 and error_text.is_visible())
    )

    assert has_error, f"Не показана ошибка для класса {error_class}"


@allure.feature("Авторизация")
@allure.story("Позитивные проверки")
@allure.title("Успешный вход по Email и паролю")
@pytest.mark.skipif(not settings.auth_login or not settings.auth_password, reason="Нужны AUTH_LOGIN и AUTH_PASSWORD")
def test_authorization_positive(page):
    auth = AuthPage(page)
    page.goto(settings.base_url)
    auth.open_form()

    auth.login(settings.auth_login, settings.auth_password)

    # Проверяем, что модальное окно входа закрылось (поле логина исчезло)
    page.locator(auth.LOGIN_INPUT).first.wait_for(state="hidden", timeout=10000)
    assert "/personal/" in page.url or "/login/" not in page.url, "Вход не выполнен"