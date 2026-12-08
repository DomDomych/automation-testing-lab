# Автоматизированное тестирование SauceDemo

Пять UI-тестов на Python, pytest и Playwright проверяют страницу входа, успешную авторизацию, добавление товара в корзину, содержимое корзины и сообщение при неверном пароле.

## Локальный запуск

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m playwright install chromium
.venv/bin/pytest -v test_login.py
```

Если Chromium Playwright недоступен, но установлен Google Chrome, можно запустить тесты через его канал:

```bash
.venv/bin/pytest -v --browser-channel chrome test_login.py
```

GitHub Actions запускает те же пять тестов при `push`, `pull_request` и вручную через `workflow_dispatch`.
