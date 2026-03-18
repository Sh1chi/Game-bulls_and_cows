"""Сервисы проверки и подсчёта для игры."""

import random

SECRET_LENGTH = 4


def generate_secret(rng: random.Random | None = None) -> str:
    """Генерирует корректный секрет из 4 уникальных цифр."""
    randomizer = rng if rng is not None else random.Random()
    secret = "".join(randomizer.sample("0123456789", SECRET_LENGTH))
    validate_secret(secret)
    return secret


def validate_secret(secret: str) -> None:
    """Проверяет корректность секрета."""
    if secret is None:
        raise ValueError("Секрет не должен быть пустым.")
    if len(secret) != SECRET_LENGTH or not secret.isdigit() or len(set(secret)) != SECRET_LENGTH:
        raise ValueError("Секрет должен содержать 4 уникальные цифры.")
