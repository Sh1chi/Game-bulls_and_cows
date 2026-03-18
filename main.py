"""Точка входа в консольное приложение."""

from bulls_and_cows.console_ui import ConsoleGameUI


def main() -> None:
    """Запускает консольный интерфейс игры."""
    ui = ConsoleGameUI()
    ui.run()


if __name__ == "__main__":
    main()
