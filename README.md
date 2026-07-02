# Document Search Service

Тестовое задание на FastAPI: поиск документов по тексту через Elasticsearch, хранение полных документов в PostgreSQL.

## Структура

Основной код лежит в шаблоне `app/src`:

- `api/v1/documents.py` - REST-методы документов;
- `models/documents.py` - SQLAlchemy-модель;
- `schemas/documents.py` - Pydantic-схемы;
- `services/search.py` - работа с Elasticsearch;
- `scripts/load_csv.py` - загрузка CSV.

## Запуск через Docker

```bash
docker compose up --build -d
```

После запуска:

- API: `http://127.0.0.1:8000`
- Swagger: `http://127.0.0.1:8000/docs`
- PostgreSQL: `localhost:5432`
- Elasticsearch: `http://127.0.0.1:9200`

Проверить контейнеры:

```bash
docker compose ps
```

Посмотреть логи API:

```bash
docker compose logs --tail=100 api
```

Остановить контейнеры:

```bash
docker compose down
```

Остановить и удалить данные PostgreSQL/Elasticsearch:

```bash
docker compose down -v
```

## Локальный запуск без Docker

```bash
venv\Scripts\python.exe -m pip install -r requirements.txt
venv\Scripts\python.exe -m uvicorn main:app --reload
```

Для локального запуска должны быть доступны PostgreSQL и Elasticsearch:

```env
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/test_task
ELASTICSEARCH_URL=http://localhost:9200
ELASTICSEARCH_INDEX=documents
```

## Загрузка CSV

Если запускаете через Docker, положите CSV в папку `app`, например `app/posts.csv`, и выполните:

```bash
docker compose exec api python -m src.scripts.load_csv posts.csv
```

Если запускаете локально из корня проекта:

```bash
venv\Scripts\python.exe -m scripts.load_csv app\posts.csv
```

Ожидаемые колонки CSV: `id`, `rubrics`, `text`, `created_date`.

В тестовом CSV может не быть колонки `id`; тогда загрузчик назначит `id` по номеру строки.
Если Excel показывает русский текст как `РЎР»РёРІ...`, это проблема открытия файла в Excel. Файл нужно читать как UTF-8; загрузчик уже делает это автоматически.

## API

Поиск первых 20 документов, отсортированных по `created_date` по убыванию:

```bash
curl "http://127.0.0.1:8000/v1/documents/search?query=пример"
```

Удаление документа из PostgreSQL и Elasticsearch:

```bash
curl -X DELETE "http://127.0.0.1:8000/v1/documents/1"
```

Ручное добавление или обновление документа:

```bash
curl -X POST "http://127.0.0.1:8000/v1/documents" ^
  -H "Content-Type: application/json" ^
  -d "{\"id\":1,\"rubrics\":[\"news\"],\"text\":\"example text\",\"created_date\":\"2024-01-01T12:00:00+00:00\"}"
```

## Проверка перед отправкой

1. Запустить сервис:

```bash
docker compose up --build -d
```

2. Убедиться, что все контейнеры запущены:

```bash
docker compose ps
```

Ожидаемо: `api`, `postgres`, `elasticsearch` находятся в статусе `Up`, а `postgres` и `elasticsearch` - `healthy`.

3. Проверить health endpoint:

```bash
curl http://127.0.0.1:8000/v1/health
```

Ожидаемый ответ:

```json
{"message":"OK"}
```

4. Добавить тестовый документ:

```bash
curl -X POST "http://127.0.0.1:8000/v1/documents" ^
  -H "Content-Type: application/json" ^
  -d "{\"id\":100,\"rubrics\":[\"test\"],\"text\":\"python fastapi elasticsearch document\",\"created_date\":\"2024-01-01T12:00:00+00:00\"}"
```

5. Найти документ:

```bash
curl "http://127.0.0.1:8000/v1/documents/search?query=fastapi"
```

В ответе должен быть документ с `id: 100`.

6. Удалить документ:

```bash
curl -X DELETE "http://127.0.0.1:8000/v1/documents/100"
```

7. Проверить, что после удаления поиск его не возвращает:

```bash
curl "http://127.0.0.1:8000/v1/documents/search?query=fastapi"
```

## OpenAPI

OpenAPI-документация сохранена в `docs.json`. Интерактивная документация доступна на `/docs`.
