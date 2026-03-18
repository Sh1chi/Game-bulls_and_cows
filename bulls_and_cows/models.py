"""Модели данных для игры."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AttemptRecord:
    """Одна запись истории попытки игрока."""

    attempt_number: int
    guess: str
    bulls: int
    cows: int


@dataclass(frozen=True)
class GameStateSnapshot:
    """Снимок текущего состояния игры."""

    status: str
    attempts_count: int
    history: tuple[AttemptRecord, ...]
    is_active: bool
    is_won: bool
    is_stopped_by_user: bool
