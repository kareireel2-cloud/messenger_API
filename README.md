# Messenger API

REST API для мессенджера на базе FastAPI и PostgreSQL. Позволяет создавать чаты, отправлять сообщения, получать историю сообщений и управлять чатами.

## Структура проекта

```
messenger_API/
├── app/                    # Модуль FastAPI приложения
│   ├── main.py            # Эндпоинты API
│   └── schemas.py          # Pydantic модели
├── db/                     # Модуль работы с БД
│   ├── config.py           # Конфигурация подключения к БД
│   ├── models.py           # SQLAlchemy модели
│   ├── crud.py             # CRUD операции
│   └── session.py          # Настройка сессий БД
├── migrations/             # Миграции Alembic
├── docker-compose.yml      # Конфигурация Docker Compose
├── Dockerfile              # Образ приложения
└── .env                    # Переменные окружения
```

## API Эндпоинты

### POST /chats/
Создать новый чат.

**Request Body:**
```json
{
  "title": "Название чата"
}
```

**Response:** Созданный чат с id, title и created_at

### POST /chats/{chat_id}/messages/
Отправить сообщение в чат.

**Request Body:**
```json
{
  "text": "Текст сообщения"
}
```

**Response:** Созданное сообщение с id, chat_id, text и created_at

**Ошибки:**
- 404 - чат не найден

### GET /chats/{chat_id}
Получить чат и последние сообщения.

**Query Parameters:**
- `limit` (optional, default=20, max=100) - количество сообщений

**Response:**
```json
{
  "chat": {
    "id": 1,
    "title": "Название чата",
    "created_at": "2026-01-28T12:00:00Z"
  },
  "messages": [
    {
      "id": 1,
      "chat_id": 1,
      "text": "Текст сообщения",
      "created_at": "2026-01-28T12:00:00Z"
    }
  ]
}
```

**Ошибки:**
- 404 - чат не найден

### DELETE /chats/{chat_id}
Удалить чат вместе со всеми сообщениями.

**Response:** 204 No Content

**Ошибки:**
- 404 - чат не найден

## Валидация данных

- **title**: не пустой, длина 1-200 символов, пробелы по краям обрезаются
- **text**: не пустой, длина 1-5000 символов, пробелы по краям обрезаются

## Запуск проекта с помощью Docker

### Требования

- Docker версии 20.10 или выше
- Docker Compose версии 2.0 или выше

### Шаг 1: Настройка переменных окружения

Создайте файл `.env` в корне проекта со следующим содержимым:

```env
DB_HOST=db
DB_PORT=5432
DB_USER=postgres
DB_PASS=your_password
DB_NAME=messenger
```

Замените `your_password` на ваш пароль для Postgres.

### Шаг 2: Запуск приложения

Соберите и запустите контейнеры:

```bash
docker compose up --build
```

### Шаг 3: Проверка работы

После успешного запуска API будет доступно по адресу:

- **API**: http://localhost:8000
- **Документация Swagger**: http://localhost:8000/docs

### Остановка приложения

Для остановки контейнеров:

```bash
docker compose down
```