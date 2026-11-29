import logging
from playwright.sync_api import Page
from core.config import settings
from ui.base_page import BasePage

logger = logging.getLogger(__name__)


class AuthPage(BasePage):
    LOGIN_INPUT = "input[name='AUTH_PHONE_OR_LOGIN']:visible"
    PASSWORD_INPUT = "input[name='USER_PASSWORD']:visible"
    CONTINUE_BUTTON = "button:has-text('Продолжить'):visible"
    SUBMIT_BUTTON = "button:has-text('Войти'):visible"

    def open_form(self) -> None:
        """Открывает модальное окно авторизации."""
        self.page.goto(f"{settings.base_url}/login/", wait_until="domcontentloaded")
        try:
            self.page.locator(self.LOGIN_INPUT).first.wait_for(state="visible", timeout=5000)
        except Exception:
            for text in ["Войти", "Личный кабинет", "Авторизация", "Вход"]:
                locator = self.page.get_by_text(text, exact=False).first
                if locator.count() and locator.is_visible():
                    locator.click()
                    break
            self.page.locator(self.LOGIN_INPUT).first.wait_for(state="visible")

    def login(self, identifier: str, password: str) -> None:
        logger.info(f"Попытка входа с логином: {identifier[:3]}***")

        login_field = self.page.locator(self.LOGIN_INPUT).first
        login_field.fill(identifier)

        continue_btn = self.page.locator(self.CONTINUE_BUTTON).first
        if continue_btn.count() and continue_btn.is_visible():
            logger.info("Клик по кнопке 'Продолжить'")
            continue_btn.click()

        # Ждем 1 секунду, чтобы сайт успел либо показать пароль, либо выдать ошибку
        self.page.wait_for_timeout(1000)

        password_field = self.page.locator(self.PASSWORD_INPUT).first
        if password_field.count() > 0 and password_field.is_visible():
            logger.info("Ввод пароля")
            password_field.fill(password)

            submit_btn = self.page.locator(self.SUBMIT_BUTTON).first
            if submit_btn.count() and submit_btn.is_visible():
                logger.info("Клик по кнопке 'Войти'")
                submit_btn.click()
        else:
            logger.info("Поле пароля не появилось. Вероятно, ошибка на первом шаге.")