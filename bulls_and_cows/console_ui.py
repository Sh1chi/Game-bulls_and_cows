"""Консольный интерфейс для игры."""

from collections.abc import Callable

from bulls_and_cows.game import BullsAndCowsGame

RULES_TEXT = [
    "Правила игры «Быки и коровы»:",
    "Угадайте секретное число из 4 уникальных цифр.",
]
EXIT_COMMAND = "выход"
NEW_GAME_COMMAND = "новая"
HISTORY_COMMAND = "история"
MENU_PROMPT = "Введите команду: новая или выход."
EXIT_MESSAGE = "Работа программы завершена."


class ConsoleGameUI:
    """Консольный слой взаимодействия с игроком."""

    def __init__(
        self,
        input_func: Callable[[], str] = input,
        output_func: Callable[[str], None] = print,
        game_factory: Callable[[], BullsAndCowsGame] = BullsAndCowsGame,
    ):
        """Создаёт объект консольного интерфейса."""
        self._input = input_func
        self._output = output_func
        self._game_factory = game_factory

    def show_rules(self) -> None:
        """Печатает краткие правила игры."""
        for line in RULES_TEXT:
            self._output(line)

    def run(self) -> None:
        """Запускает цикл стартового меню приложения."""
        self.show_rules()
        while True:
            self._output(MENU_PROMPT)
            command = self._input().strip().lower()
            if command == EXIT_COMMAND:
                self._output(EXIT_MESSAGE)
                return
            if command == NEW_GAME_COMMAND:
                self._play_single_game()
                continue
            self._output("Неизвестная команда меню. Введите «новая» или «выход».")

    def _play_single_game(self) -> None:
        """Запускает одну игровую сессию до завершения."""
        game = self._game_factory()
        self._output("Новая игра началась.")
        while game.is_active():
            attempt_number = game.get_state()["attempts_count"] + 1
            self._output(f"Попытка №{attempt_number}. Введите догадку или команду «выход».")
            user_input = self._input().strip().lower()
            should_stop = self._handle_session_command(game, user_input)
            if should_stop:
                return
            try:
                result = game.make_guess(user_input)
            except ValueError as error:
                self._output(str(error))
                continue
            self._output(self._format_turn_result(result["bulls"], result["cows"]))
            self._print_history(game)
            if game.is_won():
                attempts = game.get_state()["attempts_count"]
                self._output(f"Победа! Вы угадали число за {attempts} попыток.")
                return

    def _handle_session_command(self, game: BullsAndCowsGame, user_input: str) -> bool:
        """Обрабатывает специальные команды в активной игровой сессии."""
        if user_input == EXIT_COMMAND:
            game.stop_game()
            self._output("Игра завершена по команде пользователя.")
            return True
        if user_input == NEW_GAME_COMMAND:
            game.stop_game()
            self._output("Текущая сессия завершена. Возврат в меню новой игры.")
            return True
        if user_input == HISTORY_COMMAND:
            self._print_history(game)
            return False
        return False

    @staticmethod
    def _format_turn_result(bulls: int, cows: int) -> str:
        """Форматирует результат игрового хода."""
        return f"Результат: быки={bulls}, коровы={cows}."

    def _print_history(self, game: BullsAndCowsGame) -> None:
        """Печатает историю попыток в ходе игры."""
        history = game.get_history()
        self._output("История попыток:")
        if not history:
            self._output("История пуста.")
            return
        for attempt in history:
            self._output(
                f"#{attempt.attempt_number}: {attempt.guess} -> быки={attempt.bulls}, коровы={attempt.cows}"
            )
