import allure
import pytest
from core.config import settings
from ui.auth_page import AuthPage
from ui.catalog_page import CatalogPage


@allure.feature("Оформление заказа")
@allure.story("Сквозной сценарий")
@allure.title("E2E: Вход, поиск, корзина, оформление")
@pytest.mark.skipif(
    not all((settings.auth_login, settings.auth_password, settings.order_name, settings.order_phone)),
    reason="Нужны учетные данные и данные заказа в .env",
)
def test_create_order_end_to_end(page):
    # --- 1. Вход ---
    auth = AuthPage(page)
    page.goto(settings.base_url, wait_until="domcontentloaded")
    auth.open_form()
    auth.login(settings.auth_login, settings.auth_password)

    # Ждем, пока форма входа скроется
    page.locator(auth.LOGIN_INPUT).first.wait_for(state="hidden", timeout=10000)

    # --- 2. Поиск ---
    catalog = CatalogPage(page)
    catalog.search("ручка")
    catalog.add_first_product()

    # --- 3. Корзина ---
    page.goto(f"{settings.base_url}/basket/", wait_until="domcontentloaded")
    checkout_btn = page.locator("button.basket-btn-checkout").first
    checkout_btn.wait_for(state="visible", timeout=10000)
    checkout_btn.click()

    # --- 4. Оформление ---
    page.wait_for_url("**/order/**", timeout=10000)
    submit_order_btn = page.locator("a.btn-order-save:visible").first
    submit_order_btn.wait_for(state="visible", timeout=15000)

    # Ставим галочки
    page.locator(".offer_block .form-checkbox__box").click()
    page.locator(".licence_block .form-checkbox__box").click()

    assert page.locator("input#offer_order").is_checked(), "Галочка оферты не установлена"
    assert page.locator("input#licenses_order").is_checked(), "Галочка конфиденциальности не установлена"

    print("\n--- ДОШЛИ ДО ОФОРМЛЕНИЯ ЗАКАЗА. ГАЛОЧКИ ПОСТАВЛЕНЫ, КНОПКА НЕ НАЖАТА. ---\n")