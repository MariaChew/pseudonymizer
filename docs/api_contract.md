# API-контракт

**Статус:** реализовано (v1), этап 2  
**Источник требований:** внутренняя документация сервиса  
**Артефакт:** `openapi.json`

## 1. Принципы

- REST, JSON, UTF-8.
- Версия в пути: `/v1`.
- Единый формат ошибок (`{"error": {"code", "message"}}`).
- Версии API и модели — отдельно.
- Идемпотентность не гарантируется (каждый вызов обрабатывается независимо).

## 2. Эндпоинты

| Метод | Путь | Назначение | Статус |
|-------|------|------------|--------|
| POST | `/v1/anonymize` | Псевдонимизация текстового документа | Must |
| GET | `/v1/health` | Проверка жизнеспособности сервиса | Must |
| GET | `/v1/ready` | Псевдонимизация текстового документа | Must |

## 3. Запрос

```json
{
  "text": "Иванов Иван Иванович, тел. +7 999 111-11-11, email: ivanov@email.ru",
  "mode": "mask"
}
```

### Ограничения и поля

| Поле | Тип | Обязательное | По умолчанию | Описание |
|------|-----|--------------|--------------|----------|
| `text` | `str` | да | — | Текст документа. Максимальная длина: 50 000 символов. Пустая строка или строка только из пробелов → `422`. |
| `mode` | `str` | нет | `mask` | Режим обработки. Допустимые значения: `mask`, `tag`, `anonymize`. |

#### Режимы `mode`

Формат токена-плейсхолдера зависит от режима:

| Режим | Формат токена | Пример | `token_map` в ответе |
|-------|---------------|--------|----------------------|
| `mask` | `[TYPE_N]` | `[LAST_NAME_1]` | `null` |
| `tag` | `<TYPE_N>` | `<LAST_NAME_1>` | `null` |
| `anonymize` | `[[TYPE_N]]` | `[[LAST_NAME_1]]` | словарь `токен → значение` |

Нумерация `N` ведётся в пределах одного типа сущности, слева направо. Одинаковые значения одного типа (например, два одинаковых телефона) получают один и тот же токен (дедупликация).

## 4. Ответ

### 4.1. Успешный ответ (200 OK), `mode="mask"`

```json
{
  "pseudonymized_text": "[LAST_NAME_1] [FIRST_NAME_1] [MIDDLE_NAME_1], тел. [PHONE_1], email: [EMAIL_1]",
  "entities_found": [
    {"type": "LAST_NAME",   "text": "Иванов",            "start": 0,  "end": 6,  "confidence": 0.99},
    {"type": "FIRST_NAME",  "text": "Иван",              "start": 7,  "end": 11, "confidence": 0.99},
    {"type": "MIDDLE_NAME", "text": "Иванович",          "start": 12, "end": 20, "confidence": 0.98},
    {"type": "PHONE",       "text": "+7 999 111-11-11",  "start": 27, "end": 43, "confidence": 0.97},
    {"type": "EMAIL",       "text": "ivanov@email.ru",   "start": 52, "end": 67, "confidence": 0.99}
  ],
  "needs_human_review": false,
  "token_map": null,
  "model_version": "v1.0.0-rubert-tiny2-ner-v1",
  "request_id": "3f2c1a9e-5b7d-4c2a-9f1e-8d6a0b3c4e5f"
}
```

### 4.2. Успешный ответ (200 OK), `mode="tag"`

```json
{
  "pseudonymized_text": "<LAST_NAME_1> <FIRST_NAME_1> <MIDDLE_NAME_1>, тел. <PHONE_1>, email: <EMAIL_1>",
  "entities_found": [
    {"type": "LAST_NAME",   "text": "Иванов",            "start": 0,  "end": 6,  "confidence": 0.99},
    {"type": "FIRST_NAME",  "text": "Иван",              "start": 7,  "end": 11, "confidence": 0.99},
    {"type": "MIDDLE_NAME", "text": "Иванович",          "start": 12, "end": 20, "confidence": 0.98},
    {"type": "PHONE",       "text": "+7 999 111-11-11",  "start": 27, "end": 43, "confidence": 0.97},
    {"type": "EMAIL",       "text": "ivanov@email.ru",   "start": 52, "end": 67, "confidence": 0.99}
  ],
  "needs_human_review": false,
  "token_map": null,
  "model_version": "v1.0.0-rubert-tiny2-ner-v1",
  "request_id": "3f2c1a9e-5b7d-4c2a-9f1e-8d6a0b3c4e5f"
}
```

### 4.3. Успешный ответ (200 OK), `mode="anonymize"`

```json
{
  "pseudonymized_text": "[[LAST_NAME_1]] [[FIRST_NAME_1]] [[MIDDLE_NAME_1]], тел. [[PHONE_1]], email: [[EMAIL_1]]",
  "entities_found": [
    {"type": "LAST_NAME",   "text": "Иванов",            "start": 0,  "end": 6,  "confidence": 0.99},
    {"type": "FIRST_NAME",  "text": "Иван",              "start": 7,  "end": 11, "confidence": 0.99},
    {"type": "MIDDLE_NAME", "text": "Иванович",          "start": 12, "end": 20, "confidence": 0.98},
    {"type": "PHONE",       "text": "+7 999 111-11-11",  "start": 27, "end": 43, "confidence": 0.97},
    {"type": "EMAIL",       "text": "ivanov@email.ru",   "start": 52, "end": 67, "confidence": 0.99}
  ],
  "needs_human_review": false,
  "token_map": {
    "[[LAST_NAME_1]]": "Иванов",
    "[[FIRST_NAME_1]]": "Иван",
    "[[MIDDLE_NAME_1]]": "Иванович",
    "[[PHONE_1]]": "+7 999 111-11-11",
    "[[EMAIL_1]]": "ivanov@email.ru"
  },
  "model_version": "v1.0.0-rubert-tiny2-ner-v1",
  "request_id": "3f2c1a9e-5b7d-4c2a-9f1e-8d6a0b3c4e5f"
}
```

### Поля ответа

| Поле | Тип | Описание |
|------|-----|----------|
| `pseudonymized_text` | `str` | Копия нормализованного текста с заменёнными сущностями. |
| `entities_found` | `list[object]` | Список найденных сущностей в глобальных координатах нормализованного текста. |
| `entities_found[].type` | `str` | Тип сущности (например, `LAST_NAME`, `PHONE`). |
| `entities_found[].text` | `str` | Исходный фрагмент текста сущности (срез нормализованного текста). |
| `entities_found[].start` | `int` | Начало сущности (включительно) в нормализованном тексте. |
| `entities_found[].end` | `int` | Конец сущности (исключительно) в нормализованном тексте. |
| `entities_found[].confidence` | `float` | Уверенность модели, `[0, 1]`. |
| `needs_human_review` | `bool` | `true`, если есть хотя бы одна сущность с `confidence < confidence_threshold` (по умолчанию `0.70`, задаётся в `configs/config.py` / `CONFIDENCE_THRESHOLD`). |
| `token_map` | `dict \| null` | Словарь `токен → исходное значение`. Только при `mode="anonymize"`, иначе `null`. Живёт в рамках одного запроса. |
| `model_version` | `str` | Версия модели (по умолчанию `v1.0.0-hf`, задаётся в `configs/config.py` / `MODEL_VERSION`). |
| `request_id` | `str` (UUID) | Идентификатор запроса для трассировки. Генерируется на каждый вызов. |

#### Поддерживаемые типы сущностей

- **Имена:** `FIRST_NAME`, `LAST_NAME`, `MIDDLE_NAME`
- **Адрес:** `COUNTRY`, `REGION`, `DISTRICT`, `CITY`, `STREET`, `HOUSE`
- **Контакты:** `EMAIL`, `PHONE`, `URL`, `IP_ADDRESS`
- **Документы РФ:** `PASSPORT`, `INN`, `SNILS`, `OMS`, `CREDIT_CARD`, `DRIVER_LICENSE`, `MILITARY_ID`, `BIRTH_CERTIFICATE`

### Особенности обработки длинных документов

Документы длиннее 512 токенов разбиваются на чанки с перекрытием (до 512 токенов, overlap 64). Смещения пересчитываются в глобальные, дубли и разорванные на границе чанков сущности одного типа склеиваются (`NERModel._merge_entities`). Это гарантирует, что `text[start:end]` из `entities_found` совпадает с исходным фрагментом.

## 5. Служебные эндпоинты

### `GET /health`

Проверка жизнеспособности. Ответ `200 OK`:

```json
{"status": "ok"}
```

### `GET /ready`

Проверка готовности. Ответ `200 OK`, если NER-модель загружена:

```json
{"status": "yes", "model_version": "v1.0.0-rubert-tiny2-ner-v1"}
```

Если модель не инициализирована — `503 SERVICE_UNAVAILABLE`:

```json
{"detail": {"error": {"code": "SERVICE_UNAVAILABLE", "message": "Model is not loaded"}}}
```

## 6. Ошибки

### Целевой формат конверта

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Empty text"
  }
}
```

| HTTP | Код | Причина | Фактическое тело |
|------|-----|---------|------------------|
| 422 | `VALIDATION_ERROR` | Пустой `text` / только пробелы | `{"detail": {"error": {"code": "VALIDATION_ERROR", "message": "Empty text"}}}` |
| 422 | — (Pydantic) | Нарушение схемы: `text` > 50 000 символов, `mode` не из списка, невалидный JSON | `{"detail": [{"loc": [...], "msg": "...", "type": "..."}]}` |
| 422 | `VALIDATION_ERROR` | Превышение лимита длины после нормализации (`ensure_text_length`) | `{"detail": {"error": {"code": "VALIDATION_ERROR", "message": "..."}}}` |
| 500 | `INTERNAL_ERROR` | Необработанное исключение | `{"error": {"code": "INTERNAL_ERROR", "message": "..."}}` |
| 503 | `SERVICE_UNAVAILABLE` | Модель не загружена (эндпоинт `/ping`) | `{"detail": {"error": {"code": "SERVICE_UNAVAILABLE", "message": "Model is not loaded"}}}` |

> **Известное расхождение:** 422-ответы приходят в обёртке `{"detail": ...}` (обработчик `HTTPException` FastAPI), а 500 — без неё (`global_exception_handler`). Единый конверт без обёртки `detail` пока не достигнут — это кандидат на унификацию (например, через кастомный `http_exception_handler`).

## 7. SLA

| Параметр | Значение |
|----------|----------|
| p95 latency | ≤ 500 мс (для текста до 50 000 символов) |
| p99 | ≤ 1500 мс |
| Max text length | 50 000 символов |
| Timeout | 30 с |
| 5xx на корректных запросах | < 1% |

## 8. Версионирование

- **API:** `/v1`, `/v2`; MAJOR ломает совместимость.
- **Модель:** `model_version` в теле ответа (например, `v1.0.0-rubert-tiny2-ner-v1`). Может меняться часто без изменения API.

### Когда менять версию API

- Переименование поля `pseudonymized_text` → `masked_text`.
- Удаление поля `entities_found`, `needs_human_review`, `token_map`, `request_id`.
- Изменение обязательности полей (`text`, `mode`).
- Изменение допустимых значений `mode`.
- Изменение формата токенов (`[TYPE_N]` / `<TYPE_N>` / `[[TYPE_N]]`).
- Любое изменение, ломающее существующих клиентов.

### Когда достаточно поменять только модель

- Переобучение модели на новых данных (повышение точности).
- Входные и выходные поля остаются неизменными.
- Версия API остаётся `/v1/`, меняется только `model_version`.

### Конфигурация (env / `.env`)

| Параметр | По умолчанию | Назначение |
|----------|--------------|------------|
| `MODEL_NAME_OR_PATH` | `cointegrated/rubert-tiny2` | Имя/путь NER-модели |
| `MODEL_VERSION` | `v1.0.0-rubert-tiny2-ner-v1` | Версия модели в ответе |
| `CONFIDENCE_THRESHOLD` | `0.70` | Порог для `needs_human_review` |
| `MAX_TEXT_LENGTH` | `50_000` | Максимальная длина `text` |
| `TOKEN_MAP_TTL_SECONDS` | `300` | Объявлен в конфиге, **в текущем коде не используется** (`token_map` живёт только в рамках одного вызова) |
