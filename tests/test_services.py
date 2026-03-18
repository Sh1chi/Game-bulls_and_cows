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

    def test_validate_secret_rejects_repeated_digits(self):
        """Секрет с повторяющимися цифрами должен отклоняться."""
        expected = "Секрет должен содержать 4 уникальные цифры."
        try:
            validate_secret("1123")
            actual = ""
        except ValueError as error:
            actual = str(error)
        self.assertTrue(
            actual == expected,
            "Ожидалось сообщение о том, что секрет должен содержать уникальные цифры.",
        )


if __name__ == "__main__":
    unittest.main()
