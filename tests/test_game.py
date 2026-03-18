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


class TestBullsAndCowsInitialState(unittest.TestCase):
    """Тесты начального состояния игры."""

    def test_new_game_has_active_status_zero_attempts_and_empty_history(self):
        """Новая игра должна быть активной и без попыток."""
        game = BullsAndCowsGame(secret="1234")
        expected = ("ACTIVE", 0, 0)
        state = game.get_state()
        actual = (state["status"], state["attempts_count"], len(state["history"]))
        self.assertTrue(
            actual == expected,
            "Ожидалось состояние ACTIVE, 0 попыток и пустая история в новой игре.",
        )

    def test_new_game_can_be_created_with_auto_generated_secret(self):
        """Игра должна создаваться без явного секрета с автогенерацией."""
        game = BullsAndCowsGame()
        expected = True
        actual = len(game.get_secret_for_tests()) == 4
        self.assertTrue(
            actual == expected,
            "Ожидалось, что при создании без секрета игра автоматически сгенерирует 4-значный секрет.",
        )


class TestBullsAndCowsTurns(unittest.TestCase):
    """Тесты игровых ходов."""

    def test_make_guess_with_full_match_sets_win_and_attempt_count(self):
        """Полное совпадение должно завершать игру победой."""
        game = BullsAndCowsGame(secret="1234")
        result = game.make_guess("1234")
        state = game.get_state()
        expected = (4, 0, "WON", 1)
        actual = (result["bulls"], result["cows"], state["status"], state["attempts_count"])
        self.assertTrue(
            actual == expected,
            "Ожидалось: 4 быка, 0 коров, статус WON и 1 попытка после полного совпадения.",
        )

    def test_make_guess_is_forbidden_after_win(self):
        """После победы новые ходы должны быть запрещены."""
        game = BullsAndCowsGame(secret="1234")
        game.make_guess("1234")
        expected = "Игра завершена. Новые ходы запрещены."
        try:
            game.make_guess("5678")
            actual = ""
        except RuntimeError as error:
            actual = str(error)
        self.assertTrue(
            actual == expected,
            "Ожидалось исключение о запрете новых ходов после завершения игры победой.",
        )

    def test_stop_game_sets_stopped_by_user_status(self):
        """Ручное завершение должно переводить игру в статус STOPPED_BY_USER."""
        game = BullsAndCowsGame(secret="1234")
        game.stop_game()
        expected = "STOPPED_BY_USER"
        actual = game.get_state()["status"]
        self.assertTrue(
            actual == expected,
            "Ожидалось, что stop_game установит статус STOPPED_BY_USER.",
        )

    def test_state_methods_reflect_stopped_status(self):
        """Публичные методы статуса должны отражать ручное завершение."""
        game = BullsAndCowsGame(secret="1234")
        game.stop_game()
        expected = (False, False, True)
        actual = (game.is_active(), game.is_won(), game.is_stopped_by_user())
        self.assertTrue(
            actual == expected,
            "Ожидалось состояние: не активна, не выиграна, завершена пользователем.",
        )

    def test_get_history_returns_attempt_with_expected_content(self):
        """История должна содержать запись о попытке с номером и результатом."""
        game = BullsAndCowsGame(secret="1234")
        game.make_guess("1243")
        expected = (1, "1243", 2, 2)
        first = game.get_history()[0]
        actual = (first.attempt_number, first.guess, first.bulls, first.cows)
        self.assertTrue(
            actual == expected,
            "Ожидалось, что история сохранит номер попытки, догадку, быков и коров.",
        )


if __name__ == "__main__":
    unittest.main()
