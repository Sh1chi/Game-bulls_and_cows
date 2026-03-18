"""Консольный интерфейс для игры."""

from collections.abc import Callable

RULES_TEXT = [
    "Правила игры «Быки и коровы»:",
    "Угадайте секретное число из 4 уникальных цифр.",
]


class ConsoleGameUI:
    """Консольный слой взаимодействия с игроком."""

    def __init__(self, input_func: Callable[[], str] = input, output_func: Callable[[str], None] = print):
        """Создаёт объект консольного интерфейса."""
        self._input = input_func
        self._output = output_func

    def show_rules(self) -> None:
        """Печатает краткие правила игры."""
        for line in RULES_TEXT:
            self._output(line)
