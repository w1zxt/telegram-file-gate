# telegram-file-gate

Deliver a local file or HTTPS link after Telegram channel membership check.

## Run
Python 3.11+. Install dependencies: `pip install -r requirements.txt`.

```bash
python app.py
```

Tests: `pip install pytest && python -m pytest -q`.

## Русский
Выдача файла или ссылки после проверки подписки. Установка и запуск — команды выше. Демонстрационный проект.

## Limitations / Ограничения
Set variables from .env.example in your shell; bot must be channel admin. File or URL is not DRM; repeat delivery allowed. Live Telegram API not tested. / Настройте переменные среды, добавьте бота админом; повторная выдача разрешена.

[Portfolio](https://w1zxt.github.io/)
