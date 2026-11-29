# UI-автотесты Stroicentr

Проект использует Python, pytest, Playwright и Allure. Пароли и контактные данные не хранятся в коде.

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
cp .env.example .env
```

Заполните `.env` тестовыми данными. Для негативных тестов достаточно адреса сайта, для позитивного и сквозного сценария нужны `AUTH_LOGIN`, `AUTH_PASSWORD`, `ORDER_NAME` и `ORDER_PHONE`.

## Запуск

```bash
pytest
pytest --alluredir=allure-results
allure serve allure-results
```

Если сайт использует другой способ входа или меняет названия элементов, локаторы находятся в `ui/auth_page.py` и `ui/catalog_page.py`.
