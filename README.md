# Сервис автоматической псевдонимизации персональных данных

Сервис автоматической псевдонимизации данных: находит персональные данные (ПДн) в текстовых документах и заменяет их токенами-плейсхолдерами, чтобы документ можно было безопасно передавать на аутсорс, в тестирование, разработку или LLM без риска утечки.

## Материалы сдачи

* [Отчёт (Markdown)](https://github.com/MariaChew/pseudonymizer/blob/main/REPORT.md)
* [Презентация (PDF)](https://github.com/MariaChew/pseudonymizer/blob/main/docs/presentation.pdf)

## Команда

### Кочеткова Арина — Аналитик
- Написание жизненного цикла ИИ-системы и формулировка бизнес-задачи.
- Написание API-контракта (`docs/api_contract.md`).
- Поиск и анализ датасетов (`pii_train`, `pii_benchmark`).

### Худякова Мария — Аналитик / Data Scientist / ML Engineer / AI/MLOps Engineer
- **Data Scientist:** выбор архитектуры NER-модели, проведение экспериментов, обучение и оценка модели, анализ ошибок, тюнинг гиперпараметров, логирование.
- **ML Engineer:** разработка пайплайна предобработки и постобработки текста, интеграция NER-модели в FastAPI-сервис, написание скриптов обучения и оценки, рефакторинг кода, тесты (pytest).
- **AI/MLOps Engineer:** контейнеризация приложения, реализация REST API, подготовка плана мониторинга (latency, доля ручных правок, уверенность модели) и алертов.
- **Аналитик:** подготовка презентации и отчетных документов (`README.md`, `REPORT.md`, `presentation.pdf`)

## Возможности

- Поиск и замена ПДн в тексте: ФИО, телефоны, email, даты рождения, паспортные данные, организации, адреса (опционально).
- REST API с версионированием (`/v1`) и единым форматом ошибок.
- Режимы работы: маскирование, тегирование или псевдонимизация (замена на токены).
- Опциональный возврат таблицы соответствия `token → исходное значение` для авторизованной депсевдонимизации.
- Временное хранение карты токенов (in-memory / key-value с TTL) — сервис не накапливает чувствительные соответствия.

## Архитектура (кратко)

Сервис представляет собой модульный монолит на FastAPI с встроенной NER-моделью (на базе `rubert-base` / `rubert-tiny2`, дообученной на `pii_train`). Основные компоненты:

- **FastAPI API** — валидация запроса, версионирование, коды ошибок, выдача `request_id`.
- **Preprocessing** — нормализация текста, разбиение на предложения/токены.
- **NER-модель** — поиск и классификация сущностей ПДн в формате BIO.
- **Токенизация** — замена найденных сущностей на токены (`[PERSONSON_1]`, `[PHONE_2]`).
- **Хранилище токенов** — временное сопоставление «токен → исходное значение» с TTL.

Подробнее — в [docs/architecture.md](https://github.com/MariaChew/pseudonymizer/blob/main/docs/architecture.md).

## API

**Эндпоинт:** `POST /v1/anonymize` — псевдонимизация текстового документа.

### Пример запроса

```json
{
  "text": "Иванов Иван, тел. +7 999 111-11-11",
  "mode": "mask"
}
```
Обязательное поле: `text` (максимум 50 000 символов).

Опциональное поле: `mode`: режим обработки, по умолчанию `mask`.
Допустимые значения:
- `mask` — замена ПДн на маски вида `[LAST_NAME_1]`, `[FIRST_NAME_1]`, `[PHONE_1]`, `[EMAIL_1]` (нумерация в пределах типа сущности, слева направо);
- `tag` — замена на теги вида `<LAST_NAME_1>`, `<PHONE_1>`;
- `anonymize` — замена на псевдонимы вида `[[LAST_NAME_1]]`, `[[PHONE_1]]` с возвратом карты соответствий `token_map`.

### Пример ответа (200 OK)

```json
{
  "pseudonymized_text": "<LAST_NAME> <FIRST_NAME>, тел. <PHONE>",
  "entities_found": [
    {
      "type": "LAST_NAME",
      "text": "Иванов",
      "start": 0,
      "end": 6,
      "confidence": 0.99
    },
    {
      "type": "FIRST_NAME",
      "text": "Иван",
      "start": 7,
      "end": 11,
      "confidence": 0.99
    },
    {
      "type": "PHONE",
      "text": "+7 999 111-11-11",
      "start": 19,
      "end": 36,
      "confidence": 0.97
    },
  ],
  "needs_human_review": false,
  "token_map": null,
  "model_version": "v1.0.0-rubert-tiny2-ner-v1",
  "request_id": "3f2c1a9e-5b7d-4c2a-9f1e-8d6a0b3c4e5f"
}
```

Поля ответа:
- `pseudonymized_text` — обработанный текст;
- `entities_found` — список сущностей `{type, text, start, end, confidence}`
  в глобальных координатах исходного документа;
- `needs_human_review` — `true`, если есть сущности с уверенностью ниже порога `confidence_threshold` (по умолчанию `0.70`);
- `token_map` — словарь `токен → исходное значение` (только при `mode="anonymize"`, иначе `null`); ключи имеют формат `[[TYPE_N]]`, значения — исходные подстроки;
- `model_version` — версия модели;
- `request_id` — UUID запроса для трассировки (генерируется на каждый запрос).

### Служебные эндпоинты
- `GET /health` — проверка жизнеспособности сервиса: `{"status": "ok"}`. Используется в `healthcheck` Docker Compose.
- `GET /ready` — проверка готовности сервиса: возвращает : `{"status": "yes"}`, либо `503` с телом `{"error": {"code": "SERVICE_UNAVAILABLE", "message": "Model is not loaded"}}`, если NER-модель не инициализирована.

### Ошибки
- `422` — пустой текст (`code: "VALIDATION_ERROR"`, `message: "Empty text"`), превышение максимальной длины текста, недопустимый режим обработки или невалидный JSON;
- `500` — внутренняя ошибка (`code: "INTERNAL_ERROR"`).

Полный контракт — в [docs/api_contract.md](https://github.com/MariaChew/pseudonymizer/blob/main/docs/api_contract.md).

## Запуск через Docker

В репозитории есть готовый `Dockerfile` (расположен в папке `docker/`) и `docker-compose.yml` в корне.

### Сборка образа

Из корня репозитория выполните:

```bash
docker build -f docker/Dockerfile -t pseudonymizer .
```

`Dockerfile` использует базовый образ `python:3.12-slim`, устанавливает зависимости из `requirements.txt` и копирует исходный код из `src/`.

### Запуск контейнера

```bash
docker run --rm -p 8081:8081 pseudonymizer
```

Сервис будет доступен по адресу `http://localhost:8081`. Внутри контейнера приложение запускается через Uvicorn на порту 8081 :

```
uvicorn src.pseudonymizer.api.app:app --host 0.0.0.0 --port 8081
```

### Запуск через docker-compose
```bash
docker compose up --build
```

Сервис `pseudonymizer` публикуется на порту `8081`.

### Проверка работы

После запуска можно отправить тестовый запрос:

```bash
curl -X POST http://localhost:8081/v1/anonymize \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Иванов Иван Иванович, тел. +7 999 111-11-11",
    "mode": "mask"
  }'
```

## Разработка

Для локальной разработки без Docker:

1. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
2. Запустите сервис:
   ```bash
   uvicorn src.pseudonymizer.api.app:app --reload --port 8081
   ```

Скрипты для обучения и оценки модели находятся в папке `scripts/` (`train.py`, `evaluate.py`).