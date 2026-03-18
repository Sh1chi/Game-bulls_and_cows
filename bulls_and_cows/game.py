"""Основная логика игры «Быки и коровы»."""


class BullsAndCowsGame:
    """Сущность одной игровой сессии."""

    def __init__(self, secret: str):
        """Создаёт игру с заданным четырёхзначным секретом."""
        self._secret = secret
        self._status = "ACTIVE"
        self._attempts_count = 0
        self._history: list = []

    def get_secret_for_tests(self) -> str:
        """Возвращает секрет для тестов."""
        return self._secret

    def get_state(self) -> dict:
        """Возвращает текущее состояние игры через публичный интерфейс."""
        return {
            "status": self._status,
            "attempts_count": self._attempts_count,
            "history": list(self._history),
        }
