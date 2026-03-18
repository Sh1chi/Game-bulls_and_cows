"""Основная логика игры «Быки и коровы»."""

from bulls_and_cows.models import AttemptRecord, GameStateSnapshot
from bulls_and_cows.services import (
    calculate_bulls_and_cows,
    generate_secret,
    validate_guess,
    validate_secret,
)

WIN_BULLS_COUNT = 4
STATUS_ACTIVE = "ACTIVE"
STATUS_WON = "WON"
STATUS_STOPPED_BY_USER = "STOPPED_BY_USER"


class BullsAndCowsGame:
    """Сущность одной игровой сессии."""

    def __init__(self, secret: str | None = None):
        """Создаёт игру с заданным четырёхзначным секретом."""
        chosen_secret = self._resolve_secret(secret)
        validate_secret(chosen_secret)
        self._secret = chosen_secret
        self._status = STATUS_ACTIVE
        self._attempts_count = 0
        self._history: list[AttemptRecord] = []

    @staticmethod
    def _resolve_secret(secret: str | None) -> str:
        """Возвращает переданный секрет или генерирует новый."""
        return secret if secret is not None else generate_secret()

    def get_secret_for_tests(self) -> str:
        """Возвращает секрет для тестов."""
        return self._secret

    def get_state(self) -> dict:
        """Возвращает текущее состояние игры через публичный интерфейс."""
        return {
            "status": self._status,
            "attempts_count": self._attempts_count,
            "history": list(self._history),
            "is_active": self.is_active(),
            "is_won": self.is_won(),
            "is_stopped_by_user": self.is_stopped_by_user(),
        }

    def make_guess(self, guess: str) -> dict:
        """Выполняет ход игрока и возвращает результат подсчёта."""
        if self._status != STATUS_ACTIVE:
            raise RuntimeError("Игра завершена. Новые ходы запрещены.")
        validate_guess(guess)
        bulls, cows = calculate_bulls_and_cows(self._secret, guess)
        self._attempts_count += 1
        attempt_record = AttemptRecord(self._attempts_count, guess, bulls, cows)
        result = {
            "attempt_number": attempt_record.attempt_number,
            "guess": attempt_record.guess,
            "bulls": attempt_record.bulls,
            "cows": attempt_record.cows,
        }
        self._history.append(attempt_record)
        if bulls == WIN_BULLS_COUNT:
            self._status = STATUS_WON
        return result

    def stop_game(self) -> None:
        """Завершает игру по команде пользователя."""
        if self._status == STATUS_ACTIVE:
            self._status = STATUS_STOPPED_BY_USER

    def get_history(self) -> list[AttemptRecord]:
        """Возвращает копию истории попыток."""
        return list(self._history)

    def get_state_snapshot(self) -> GameStateSnapshot:
        """Возвращает dataclass-снимок состояния игры."""
        return GameStateSnapshot(
            status=self._status,
            attempts_count=self._attempts_count,
            history=tuple(self._history),
            is_active=self.is_active(),
            is_won=self.is_won(),
            is_stopped_by_user=self.is_stopped_by_user(),
        )

    def is_active(self) -> bool:
        """Возвращает True, если игра активна."""
        return self._status == STATUS_ACTIVE

    def is_won(self) -> bool:
        """Возвращает True, если игра завершена победой."""
        return self._status == STATUS_WON

    def is_stopped_by_user(self) -> bool:
        """Возвращает True, если игра завершена пользователем."""
        return self._status == STATUS_STOPPED_BY_USER
