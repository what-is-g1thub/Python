# Лабораторная работа 11 — Вариант 11

## Запуск
- `python main.py` — анализ `todos.json`, сохранение `leaders.json` и `selected.json`.
- `python test_analysis.py` — проверки.
- `python fetch_profile.py` — меню источников профиля (сеть / локальный файл).

## Вариант 11
`select_tasks(todos, user_id, parameter)`:
1. отбирает задачи `userId`;
2. оставляет `completed == true`;
3. название содержит подстроку `parameter` без учёта регистра.
Для `user_id=5`, `parameter="и"` → `[5]` (только «Списки»). Пустой ввод подстроки в `main.py` отклоняется повторным запросом.

## HTTP
- Адрес `https://api.github.com/users/<login>` — профиль пользователя по логину.
- GET — чтение ресурса.
- `timeout=10` ограничивает ожидание.
- `HTTPError` — статус ответа (404, 403, 429); `URLError`/`TimeoutError` — сеть; `ValueError` — пустой ответ/не та структура; `OSError` — запись файла.

## Дополнительно: меню источников
`fetch_profile.py` предлагает меню из трёх пунктов: сеть GitHub, локальный `profile_sample.json`, выход. Оба источника проверяются одной функцией `print_profile`, результат сохраняется в `profile.json`. Отсутствие интернета не снижает оценку — используйте локальный режим.
