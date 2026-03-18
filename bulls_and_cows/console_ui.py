"""Консольный интерфейс для игры."""

from collections.abc import Callable


class ConsoleGameUI:
    """Консольный слой взаимодействия с игроком."""

    def __init__(self, input_func: Callable[[], str] = input, output_func: Callable[[str], None] = print):
        """Создаёт объект консольного интерфейса."""
        self._input = input_func
        self._output = output_func

    def show_rules(self) -> None:
        """Печатает краткие правила игры."""
        self._output("Правила игры «Быки и коровы»:")
        self._output("Угадайте секретное число из 4 уникальных цифр.")
