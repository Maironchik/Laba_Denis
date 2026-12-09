def validate_todos(data):
    """Проверяет структуру списка задач."""
    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()

    for index, todo in enumerate(data, start=1):
        if not isinstance(todo, dict):
            raise ValueError(
                f"Запись {index} должна быть словарём"
            )

        for field in ("id", "userId"):
            value = todo.get(field)

            if type(value) is not int or value <= 0:
                raise ValueError(
                    f"Запись {index}: {field} "
                    "должен быть положительным целым числом"
                )

        task_id = todo["id"]

        if task_id in seen_ids:
            raise ValueError(
                f"Повторяется id задачи: {task_id}"
            )

        seen_ids.add(task_id)

        title = todo.get("title")

        if not isinstance(title, str) or not title.strip():
            raise ValueError(
                f"Запись {index}: title должен быть непустой строкой"
            )

        if type(todo.get("completed")) is not bool:
            raise ValueError(
                f"Запись {index}: completed должен быть bool"
            )


def completion_counts(todos):
    counts = {}

    for todo in todos:
        user_id = todo["userId"]

        if user_id not in counts:
            counts[user_id] = 0

        if todo["completed"]:
            counts[user_id] += 1

    return counts


def top_users(counts):
    if not counts:
        return []

    maximum = max(counts.values())

    if maximum == 0:
        return []

    return sorted(
        user_id
        for user_id, count in counts.items()
        if count == maximum
    )


def select_tasks(todos, user_id, parameter=None):
    """выбирает незавершённые задачи пользователя."""
    result = []

    for todo in todos:
        if todo["userId"] == user_id and not todo["completed"]:
            result.append(todo)

    return result
