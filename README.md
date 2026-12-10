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
- **Data Scientist:** выбор архитектуры NER-модели (`rubert-base` / `rubert-tiny2`), проведение экспериментов, обучение и оценка модели на `pii_train` и `pii_benchmark`, анализ ошибок, тюнинг гиперпараметров, логирование.
- **ML Engineer:** разработка пайплайна предобработки и постобработки текста, интеграция NER-модели в FastAPI-сервис, написание скриптов обучения (`scripts/train.py`) и оценки (`scripts/evaluate.py`), рефакторинг кода, тесты (pytest).
- **AI/MLOps Engineer:** контейнеризация приложения (`Dockerfile`, `docker-compose.yml`), реализация REST API, подготовка плана мониторинга (latency, доля ручных правок, уверенность модели) и алертов.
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
- **Токенизация** — замена найденных сущностей на токены (`[PERSON_1]`, `[PHONE_2]`).
- **Хранилище токенов** — временное сопоставление «токен → исходное значение» с TTL.

Подробнее — в [docs/architecture.md](https://github.com/MariaChew/pseudonymizer/blob/main/docs/architecture.md).

## API

**Эндпоинт:** `POST /v1/anonymize` — псевдонимизация текстового документа.

### Пример запроса

```json
{
  "document_text": "Иванов Иван Иванович, тел. +7 999 111-11-11, email: ivanov@email.ru",
  "document_id": "doc_1",
  "anonymize_types": ["name", "phone", "email"],
  "return_mapping": false
}
```

Обязательные поля: `document_text` (максимум 50 000 символов) и `document_id` (уникальный идентификатор для трассировки). Поле `anonymize_types` опционально: если не передано, заменяются все поддерживаемые типы.

### Пример ответа (200 OK)

```json
{
  "anonymized_text": ", тел. , email: ",
  "entities_found": [
    {"type": "name", "token": "[PERSON_1]"},
    {"type": "phone", "token": "[PHONE_2]"},
    {"type": "email", "token": "[EMAIL_3]"}
  ],
  "model_version": "2026-01-01"
}
```

Если `return_mapping: true`, в ответе также возвращаются поля `original` в `entities_found` и массив `mapping` с парами `token → value`.

Полный контракт — в [docs/api_contract.md](https://github.com/MariaChew/pseudonymizer/blob/main/docs/api_contract.md).

## Запуск через Docker

В репозитории есть готовый `Dockerfile` (расположен в папке `docker/`).

### Сборка образа

Из корня репозитория выполните:

```bash
docker build -f docker/Dockerfile -t pseudonymizer .
```

`Dockerfile` использует базовый образ `python:3.12-slim`, устанавливает зависимости из `requirements.txt` и копирует исходный код из `src/`.

### Запуск контейнера

```bash
docker run --rm -p 8000:8000 pseudonymizer
```

Сервис будет доступен по адресу `http://localhost:8000`. Внутри контейнера приложение запускается через Uvicorn на порту 8000:

```
uvicorn src.pseudonymizer.api.app:app --host 0.0.0.0 --port 8000
```

### Проверка работы

После запуска можно отправить тестовый запрос:

```bash
curl -X POST http://localhost:8000/v1/anonymize \
  -H "Content-Type: application/json" \
  -d '{
    "document_text": "Иванов Иван Иванович, тел. +7 999 111-11-11",
    "document_id": "test_1",
    "anonymize_types": ["name", "phone"]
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
   uvicorn src.pseudonymizer.api.app:app --reload --port 8000
   ```

Скрипты для обучения и оценки модели находятся в папке `scripts/` (`train.py`, `evaluate.py`).