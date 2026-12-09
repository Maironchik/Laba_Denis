import json
from pathlib import Path
from tempfile import TemporaryDirectory

from analysis import (
    validate_todos,
    completion_counts,
    top_users,
    select_tasks,
)


TODOS = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]


validate_todos(TODOS)

counts = completion_counts(TODOS)
assert counts == {5: 2, 10: 2}
assert top_users(counts) == [5, 10]

leader_tasks = [
    todo
    for todo in TODOS
    if todo["completed"] and todo["userId"] in top_users(counts)
]

assert [todo["id"] for todo in leader_tasks] == [1, 3, 4, 5]

selected = select_tasks(TODOS, 5)
assert [todo["id"] for todo in selected] == [2]

assert select_tasks(TODOS, 999) == []

assert completion_counts([]) == {}
assert top_users({}) == []

only_uncompleted = [
    {"id": 1, "userId": 7, "title": "Задача", "completed": False},
    {"id": 2, "userId": 8, "title": "Другая", "completed": False},
]

assert completion_counts(only_uncompleted) == {7: 0, 8: 0}
assert top_users(completion_counts(only_uncompleted)) == []

single_leader = {7: 3, 8: 1}
assert top_users(single_leader) == [7]

several_leaders = {10: 2, 5: 2, 3: 1}
assert top_users(several_leaders) == [5, 10]

assert select_tasks(TODOS, 10) == []

original = [todo.copy() for todo in TODOS]
select_tasks(TODOS, 5)
assert TODOS == original


def must_raise(data):
    try:
        validate_todos(data)
    except ValueError:
        pass
    else:
        assert False, "Ожидался ValueError"


must_raise({"id": 1})
must_raise([
    {"id": 1, "userId": 5, "title": "A", "completed": True},
    {"id": 1, "userId": 6, "title": "B", "completed": False},
])

must_raise([
    {"id": 1, "title": "Задача", "completed": True}
])

must_raise([
    {"id": 1, "userId": 5, "title": "Задача", "completed": "false"}
])

must_raise([
    {"id": True, "userId": 5, "title": "Задача", "completed": True}
])

must_raise([
    {"id": 1, "userId": True, "title": "Задача", "completed": True}
])

with TemporaryDirectory() as directory:
    path = Path(directory) / "selected.json"

    with open(path, "w", encoding="utf-8") as file:
        json.dump(selected, file, ensure_ascii=False, indent=2)

    with open(path, "r", encoding="utf-8") as file:
        restored = json.load(file)

    assert restored == selected

print("Все проверки пройдены!")
