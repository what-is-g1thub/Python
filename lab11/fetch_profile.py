import json
import socket
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch_profile(login):
    if not login.strip():
        raise ValueError("Логин не должен быть пустым")
    url = "https://api.github.com/users/" + quote(login.strip(), safe="")
    request = Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "python-course-lab11",
    })
    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Ответ не похож на профиль пользователя")
    return data


def load_local_profile(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, dict) or not isinstance(data.get("login"), str):
        raise ValueError("Локальный файл не похож на профиль")
    return data


def print_profile(data, source):
    """Общая функция вывода профиля для сети и локального файла."""
    print(f"Источник: {source}")
    print(f"login: {data.get('login')}")
    print(f"id: {data.get('id')}")
    print(f"name: {data.get('name')}")


def save_profile(data, path):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)


def main():
    folder = Path(__file__).resolve().parent
    output = folder / "profile.json"
    local = folder / "profile_sample.json"

    while True:
        print("\n1. Сеть (GitHub)   2. Локальный пример   3. Выход")
        choice = input("Источник: ").strip()
        if choice == "3":
            return
        if choice not in ("1", "2"):
            print("Неизвестная команда")
            continue
        try:
            if choice == "1":
                data = fetch_profile(input("Логин GitHub: "))
                source = "сеть GitHub"
            else:
                data = load_local_profile(local)
                source = f"локальный файл {local.name}"
            print_profile(data, source)
            save_profile(data, output)
            print(f"Профиль сохранён: {output.name}")
        except HTTPError as error:
            print(f"Сервер вернул HTTP {error.code}")
        except (URLError, TimeoutError, socket.timeout):
            print("Не удалось получить ответ по сети")
        except FileNotFoundError:
            print(f"Локальный файл не найден: {local}")
        except (ValueError, UnicodeError) as error:
            print(f"Ошибка данных: {error}")
        except OSError as error:
            print(f"Ошибка доступа: {error}")


if __name__ == "__main__":
    main()
