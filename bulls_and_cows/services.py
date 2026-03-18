"""Сервисы проверки и подсчёта для игры."""


def validate_secret(secret: str) -> None:
    """Проверяет корректность секрета."""
    if secret is None:
        raise ValueError("Секрет не должен быть пустым.")
    if len(secret) != 4 or not secret.isdigit() or len(set(secret)) != 4:
        raise ValueError("Секрет должен содержать 4 уникальные цифры.")
