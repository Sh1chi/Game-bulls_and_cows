"""Сервисы проверки и подсчёта для игры."""

SECRET_LENGTH = 4


def validate_secret(secret: str) -> None:
    """Проверяет корректность секрета."""
    if secret is None:
        raise ValueError("Секрет не должен быть пустым.")
    if len(secret) != SECRET_LENGTH or not secret.isdigit() or len(set(secret)) != SECRET_LENGTH:
        raise ValueError("Секрет должен содержать 4 уникальные цифры.")
