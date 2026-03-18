"""Тесты сервисного слоя."""

import random
import unittest

from bulls_and_cows.services import (
    calculate_bulls_and_cows,
    generate_secret,
    validate_guess,
    validate_secret,
)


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


class TestGuessValidation(unittest.TestCase):
    """Тесты валидации пользовательской догадки."""

    def test_validate_guess_rejects_empty_input(self):
        """Пустая строка должна отклоняться при вводе догадки."""
        expected = "Догадка не должна быть пустой."
        try:
            validate_guess("")
            actual = ""
        except ValueError as error:
            actual = str(error)
        self.assertTrue(
            actual == expected,
            "Ожидалось сообщение об ошибке для пустой строки догадки.",
        )

    def test_validate_guess_rejects_repeated_digits(self):
        """Догадка с повторяющимися цифрами должна отклоняться."""
        expected = "Догадка должна содержать 4 уникальные цифры."
        try:
            validate_guess("1223")
            actual = ""
        except ValueError as error:
            actual = str(error)
        self.assertTrue(
            actual == expected,
            "Ожидалось сообщение о необходимости 4 уникальных цифр в догадке.",
        )


class TestSecretGeneration(unittest.TestCase):
    """Тесты генерации секрета."""

    def test_generate_secret_returns_four_unique_digits(self):
        """Автогенерация должна возвращать 4 уникальные цифры."""
        secret = generate_secret(random.Random(1))
        expected = True
        actual = len(secret) == 4 and secret.isdigit() and len(set(secret)) == 4
        self.assertTrue(
            actual == expected,
            "Ожидалось, что generate_secret вернёт строку из 4 уникальных цифр.",
        )


class TestBullsAndCowsCalculator(unittest.TestCase):
    """Тесты подсчёта быков и коров."""

    def test_calculate_returns_four_bulls_for_full_match(self):
        """Полное совпадение должно давать 4 быка и 0 коров."""
        expected = (4, 0)
        actual = calculate_bulls_and_cows("1234", "1234")
        self.assertTrue(
            actual == expected,
            "Ожидалось 4 быка и 0 коров при полном совпадении секрета и догадки.",
        )

    def test_calculate_returns_mixed_bulls_and_cows(self):
        """Смешанный случай должен корректно считать быков и коров."""
        expected = (1, 3)
        actual = calculate_bulls_and_cows("1234", "1423")
        self.assertTrue(
            actual == expected,
            "Ожидалось 1 бык и 3 коровы для секрета 1234 и догадки 1423.",
        )

    def test_calculate_returns_zero_when_no_matches(self):
        """При отсутствии совпадений должно быть 0 быков и 0 коров."""
        expected = (0, 0)
        actual = calculate_bulls_and_cows("1234", "5678")
        self.assertTrue(
            actual == expected,
            "Ожидалось 0 быков и 0 коров, если ни одна цифра не совпала.",
        )


if __name__ == "__main__":
    unittest.main()
