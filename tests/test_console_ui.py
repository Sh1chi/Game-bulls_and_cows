"""Тесты консольного интерфейса."""

import io
import unittest

from bulls_and_cows.console_ui import ConsoleGameUI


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


if __name__ == "__main__":
    unittest.main()
