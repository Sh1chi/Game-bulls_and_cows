"""Основная логика игры «Быки и коровы»."""


class BullsAndCowsGame:
    """Сущность одной игровой сессии."""

    def __init__(self, secret: str):
        """Создаёт игру с заданным четырёхзначным секретом."""
        self._secret = secret

    def get_secret_for_tests(self) -> str:
        """Возвращает секрет для тестов."""
        return self._secret
