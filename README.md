## Запуск проекта

### 1. Установка зависимостей

```bash
python -m venv .venv
```

Активация окружения Windows:

```bash
.venv\Scripts\activate
```

Установка зависимостей:

```bash
pip install -r requirements.txt
```

### 2. Настройка окружения

Создать файл `.env` и указать параметры подключения к PostgreSQL:

```env
POSTGRES_USER=user
POSTGRES_PASSWORD=password
POSTGRES_DB=task_db
```

### 3. Запуск базы данных

Запустить PostgreSQL через Docker Compose:

```bash
docker compose up -d
```

### 4. Применение миграций

```bash
alembic upgrade head
```

### 5. Запуск сервера

```bash
uvicorn app.main:app --reload
```

Документация Swagger:

`http://127.0.0.1:8000/docs`

---

## Endpoints

### Users — управление пользователями

| Метод | Endpoint | Описание | Доступ |
|---|---|---|---|
| POST | `/users/` | Регистрация пользователя | Публичный |
| GET | `/users/` | Авторизация, получение JWT | Публичный |
| PUT | `/users/me` | Обновление собственного профиля | Авторизованный |
| DELETE | `/users/me` | Удаление собственного аккаунта | Авторизованный |
| PUT | `/users/?user_id={id}` | Изменение данных пользователя | Администратор |
| DELETE | `/users/?user_id={id}` | Удаление пользователя | Администратор |

### Tasks — управление задачами

| Метод | Endpoint | Описание |
|---|---|---|
| POST | `/tasks/` | Создание задачи |
| GET | `/tasks/?task_id={id}` | Получение задачи по ID |
| GET | `/tasks/all` | Получение всех задач пользователя |
| PUT | `/tasks/?task_id={id}` | Полное обновление задачи |
| PATCH | `/tasks/?task_id={id}` | Частичное обновление задачи |
| DELETE | `/tasks/?task_id={id}` | Удаление задачи |

Дополнительный параметр для получения задач:

- `task_status` — фильтрация задач по статусу.

### Analytics — аналитика

| Метод | Endpoint | Описание |
|---|---|---|
| GET | `/analitics/` | Получение графика статистики задач пользователя |
