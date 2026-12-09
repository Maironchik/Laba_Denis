import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


FOLDER = Path(__file__).resolve().parent
SAMPLE_FILE = FOLDER / "profile_sample.json"
OUTPUT_FILE = FOLDER / "profile.json"


def fetch_profile(login):
    if not login.strip():
        raise ValueError("Логин не должен быть пустым")

    url = "https://api.github.com/users/" + quote(
        login.strip(),
        safe=""
    )

    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "python-course-lab11",
        },
    )

    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    if not isinstance(data, dict):
        raise ValueError("Ответ должен быть JSON-объектом")

    if not isinstance(data.get("login"), str):
        raise ValueError("В ответе отсутствует логин пользователя")

    return data


def load_sample():
    with open(SAMPLE_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, dict):
        raise ValueError("Учебный профиль должен быть объектом")

    if not isinstance(data.get("login"), str):
        raise ValueError("В учебном профиле отсутствует login")

    return data


def display_profile(data):
    print("Профиль пользователя:")
    print("Логин:", data["login"])
    print("ID:", data.get("id"))
    print("Имя:", data.get("name"))

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=2
        )

    print("Профиль сохранён в profile.json")


def main():
    print("=== Получение профиля GitHub ===")
    print("1 — запрос через интернет")
    print("2 — локальный учебный профиль")

    choice = input("Выберите источник: ").strip()

    try:
        if choice == "1":
            login = input("Логин GitHub: ")
            data = fetch_profile(login)

        elif choice == "2":
            data = load_sample()
            print("Используются локальные учебные данные.")

        else:
            print("Ошибка: выберите 1 или 2.")
            return

        display_profile(data)

    except HTTPError as error:
        print(f"Сервер вернул HTTP {error.code}")

    except (URLError, TimeoutError, socket.timeout):
        print("Не удалось получить ответ по сети.")

    except json.JSONDecodeError as error:
        print(f"Ошибка JSON: {error}")

    except (ValueError, UnicodeError) as error:
        print(f"Ошибка данных: {error}")

    except OSError as error:
        print(f"Ошибка доступа к файлу: {error}")


if __name__ == "__main__":
    main()
