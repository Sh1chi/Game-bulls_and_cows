"""Модели данных для игры."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AttemptRecord:
    """Одна запись истории попытки игрока."""

    attempt_number: int
    guess: str
    bulls: int
    cows: int
