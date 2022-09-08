# TODO CLI - Local Task Manager

Простое и мощное приложение для управления задачами из командной строки с использованием SQLite.

## Установка

```bash
pip install -e .
```

## Использование

```bash
# Основной запуск
python todo.py

# Или после установки
todo

# Добавить задачу
python todo.py add "Моя задача" -d "Описание" -t "тег1,тег2" -p high

# Показать все задачи
python todo.py list

# Фильтрация
python todo.py list --priority high --status pending
python todo.py list --search "поиск"

# Управление задачами
python todo.py complete 1
python todo.py edit 1 --title "Новое название"
python todo.py delete 1

# Статистика
python todo.py stats

# Экспорт/импорт
python todo.py export -o backup.json
python todo.py import -i backup.json
```

## Возможности

- ✅ Создание, редактирование, удаление задач
- ✅ Приоритеты (low, medium, high) с цветовыми индикаторами
- ✅ Фильтрация по статусу, тегам, дате, приоритету
- ✅ Текстовый поиск по названию и описанию
- ✅ Экспорт/импорт в JSON формате
- ✅ Статистика выполнения задач
- ✅ Красивое табличное отображение
- ✅ Без внешних зависимостей

## Требования

- Python 3.10+
- Встроенные модули Python (sqlite3, argparse, json, datetime)