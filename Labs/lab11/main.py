import json
from pathlib import Path

from analysis import (
    validate_todos,
    completion_counts,
    top_users,
    select_tasks,
)


FOLDER = Path(__file__).resolve().parent
TODOS_FILE = FOLDER / "todos.json"
LEADERS_FILE = FOLDER / "leaders.json"
SELECTED_FILE = FOLDER / "selected.json"


def read_positive_integer():
    while True:
        value = input("Введите положительный user_id: ")

        try:
            number = int(value)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue

        if number <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue

        return number


def main():
    try:
        with open(TODOS_FILE, "r", encoding="utf-8") as file:
            todos = json.load(file)

        validate_todos(todos)

        counts = completion_counts(todos)
        leaders = top_users(counts)

        leader_tasks = [
            todo
            for todo in todos
            if todo["completed"] and todo["userId"] in leaders
        ]

        user_id = read_positive_integer()
        selected = select_tasks(todos, user_id)

        with open(LEADERS_FILE, "w", encoding="utf-8") as file:
            json.dump(
                leader_tasks,
                file,
                ensure_ascii=False,
                indent=2
            )

        with open(SELECTED_FILE, "w", encoding="utf-8") as file:
            json.dump(
                selected,
                file,
                ensure_ascii=False,
                indent=2
            )

        print("\nКоличество завершённых задач:")
        for user_id, count in sorted(counts.items()):
            print(f"Пользователь {user_id}: {count}")

        print("\nЛидеры:", leaders)
        print("Задачи лидеров сохранены в leaders.json")
        print("Выбранные задачи сохранены в selected.json")

    except FileNotFoundError:
        print("Ошибка: файл todos.json не найден.")

    except json.JSONDecodeError as error:
        print(
            f"Ошибка JSON: строка {error.lineno}, "
            f"столбец {error.colno}: {error.msg}"
        )

    except UnicodeDecodeError:
        print("Ошибка: файл должен быть в кодировке UTF-8.")

    except ValueError as error:
        print("Ошибка структуры данных:", error)

    except OSError as error:
        print("Ошибка доступа к файлу:", error)


if __name__ == "__main__":
    main()
