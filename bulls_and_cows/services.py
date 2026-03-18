"""Сервисы проверки и подсчёта для игры."""

import random

SECRET_LENGTH = 4
SECRET_VALIDATION_ERROR = "Секрет должен содержать 4 уникальные цифры."
GUESS_VALIDATION_ERROR = "Догадка должна содержать 4 уникальные цифры."


def _is_valid_four_unique_digits(value: str) -> bool:
    """Проверяет, что строка состоит из 4 уникальных цифр."""
    return len(value) == SECRET_LENGTH and value.isdigit() and len(set(value)) == SECRET_LENGTH


def _count_common_digits(secret: str, guess: str) -> int:
    """Считает количество общих цифр между секретом и догадкой."""
    return sum(1 for digit in guess if digit in secret)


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
    if not _is_valid_four_unique_digits(secret):
        raise ValueError(SECRET_VALIDATION_ERROR)


def validate_guess(guess: str) -> None:
    """Проверяет корректность пользовательской догадки."""
    if guess == "":
        raise ValueError("Догадка не должна быть пустой.")
    if not _is_valid_four_unique_digits(guess):
        raise ValueError(GUESS_VALIDATION_ERROR)


def calculate_bulls_and_cows(secret: str, guess: str) -> tuple[int, int]:
    """Возвращает количество быков и коров для пары секрет/догадка."""
    bulls = sum(1 for index, digit in enumerate(guess) if secret[index] == digit)
    common_digits = _count_common_digits(secret, guess)
    cows = common_digits - bulls
    return bulls, cows
