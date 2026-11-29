from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, path: str = "") -> None:
        self.page.goto(path, wait_until="domcontentloaded")

    def has_visible_text(self, text: str) -> bool:
        return self.page.get_by_text(text, exact=False).first.is_visible()

