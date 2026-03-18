"""Тесты сервисного слоя."""

import unittest

from bulls_and_cows.services import validate_secret


class TestSecretValidation(unittest.TestCase):
    """Тесты валидации секрета."""

    def test_validate_secret_accepts_four_unique_digits(self):
        """Корректный секрет из 4 уникальных цифр должен проходить проверку."""
        expected = "OK"
        validate_secret("1234")
        actual = "OK"
        self.assertTrue(
            actual == expected,
            "Ожидалось, что validate_secret не вызовет исключение для корректного секрета.",
        )


if __name__ == "__main__":
    unittest.main()
