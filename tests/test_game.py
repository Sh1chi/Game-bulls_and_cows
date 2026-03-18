"""Тесты игрового слоя."""

import unittest

from bulls_and_cows.game import BullsAndCowsGame


class TestBullsAndCowsGameCreation(unittest.TestCase):
    """Тесты создания игры."""

    def test_create_game_with_valid_manual_secret(self):
        """Игра должна создаваться с корректным ручным секретом."""
        expected = "1234"
        actual = BullsAndCowsGame(secret="1234").get_secret_for_tests()
        self.assertTrue(
            actual == expected,
            "Ожидалось, что игра сохранит переданный корректный секрет без изменений.",
        )


if __name__ == "__main__":
    unittest.main()
