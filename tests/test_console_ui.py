"""Тесты консольного интерфейса."""

import io
import unittest

from bulls_and_cows.console_ui import ConsoleGameUI
from bulls_and_cows.game import BullsAndCowsGame


class TestConsoleGameUIRules(unittest.TestCase):
    """Тесты правил и стартовых сообщений."""

    def test_show_rules_prints_russian_rules_text(self):
        """Правила в начале работы должны выводиться на русском языке."""
        output_buffer = io.StringIO()
        ui = ConsoleGameUI(input_func=lambda: "выход", output_func=lambda text: output_buffer.write(text + "\n"))
        ui.show_rules()
        expected = True
        actual = "Правила игры" in output_buffer.getvalue()
        self.assertTrue(
            actual == expected,
            "Ожидалось, что в выводе правил будет русскоязычный заголовок «Правила игры».",
        )


class TestConsoleGameUIMenu(unittest.TestCase):
    """Тесты стартового меню и выхода."""

    def test_run_allows_exit_command_from_menu(self):
        """Команда выхода в меню должна завершать приложение."""
        output_buffer = io.StringIO()
        commands = iter(["выход"])
        ui = ConsoleGameUI(input_func=lambda: next(commands), output_func=lambda text: output_buffer.write(text + "\n"))
        ui.run()
        expected = True
        actual = "Работа программы завершена." in output_buffer.getvalue()
        self.assertTrue(
            actual == expected,
            "Ожидалось итоговое русскоязычное сообщение при завершении по команде выхода.",
        )

    def test_run_allows_new_game_and_prints_win_message(self):
        """Команда новой игры и правильная догадка должны завершаться победным сообщением."""
        output_buffer = io.StringIO()
        commands = iter(["новая", "1234", "выход"])
        ui = ConsoleGameUI(
            input_func=lambda: next(commands),
            output_func=lambda text: output_buffer.write(text + "\n"),
            game_factory=lambda: BullsAndCowsGame(secret="1234"),
        )
        ui.run()
        expected = True
        actual = "Победа! Вы угадали число за 1 попыток." in output_buffer.getvalue()
        self.assertTrue(
            actual == expected,
            "Ожидалось русскоязычное сообщение о победе и количестве попыток после угадывания секрета.",
        )

    def test_run_shows_history_by_history_command(self):
        """Команда «история» во время игры должна выводить историю попыток."""
        output_buffer = io.StringIO()
        commands = iter(["новая", "1243", "история", "выход", "выход"])
        ui = ConsoleGameUI(
            input_func=lambda: next(commands),
            output_func=lambda text: output_buffer.write(text + "\n"),
            game_factory=lambda: BullsAndCowsGame(secret="1234"),
        )
        ui.run()
        expected = True
        actual = "История попыток:" in output_buffer.getvalue()
        self.assertTrue(
            actual == expected,
            "Ожидалось, что команда «история» выведет русскоязычный заголовок истории попыток.",
        )

    def test_run_handles_new_game_command_inside_active_game(self):
        """Команда «новая» внутри активной игры должна завершать текущую сессию."""
        output_buffer = io.StringIO()
        commands = iter(["новая", "новая", "выход"])
        ui = ConsoleGameUI(
            input_func=lambda: next(commands),
            output_func=lambda text: output_buffer.write(text + "\n"),
            game_factory=lambda: BullsAndCowsGame(secret="1234"),
        )
        ui.run()
        expected = True
        actual = "Текущая сессия завершена. Возврат в меню новой игры." in output_buffer.getvalue()
        self.assertTrue(
            actual == expected,
            "Ожидалось сообщение о завершении текущей сессии при вводе команды «новая» во время игры.",
        )

    def test_run_prints_history_after_each_correct_turn(self):
        """После корректного хода интерфейс должен выводить историю попыток."""
        output_buffer = io.StringIO()
        commands = iter(["новая", "1243", "выход", "выход"])
        ui = ConsoleGameUI(
            input_func=lambda: next(commands),
            output_func=lambda text: output_buffer.write(text + "\n"),
            game_factory=lambda: BullsAndCowsGame(secret="1234"),
        )
        ui.run()
        expected = True
        actual = output_buffer.getvalue().count("История попыток:") >= 1
        self.assertTrue(
            actual == expected,
            "Ожидалось, что после корректного хода интерфейс автоматически напечатает историю попыток.",
        )


if __name__ == "__main__":
    unittest.main()
