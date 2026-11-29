from playwright.sync_api import Page

from core.config import settings
from ui.base_page import BasePage


class CatalogPage(BasePage):
    def search(self, query: str) -> None:
        # Переходим в каталог, если мы не там
        if "/catalog" not in self.page.url:
            self.page.goto(f"{settings.base_url}/catalog/", wait_until="domcontentloaded")

        # Ищем видимое поле поиска
        search_input = self.page.locator("input[name='q']:visible").first

        # Если поле не видно сразу (скрыто в шапке), кликаем на иконку поиска
        if not search_input.count() or not search_input.is_visible():
            # Ищем кнопку открытия поиска (иконка лупы)
            search_btn = self.page.locator(".header-search__mobile, [title='Поиск'], .search-btn").first
            if search_btn.count() and search_btn.is_visible():
                search_btn.click()
                # Ждем появления поля
                search_input = self.page.locator("input[name='q']:visible").first
                search_input.wait_for(state="visible")

        # Вводим запрос и нажимаем Enter
        search_input.fill(query)
        search_input.press("Enter")

        # Ждем загрузки результатов (появления заголовка или карточек товара)
        self.page.wait_for_selector(".catalog-section, .item-card, .product-item, h1", timeout=10000)

    def add_first_product(self) -> None:
        button = self.page.get_by_role("button", name="Добавить в корзину").first
        if not button.count():
            button = self.page.get_by_text("В корзину", exact=False).first
        button.click()

