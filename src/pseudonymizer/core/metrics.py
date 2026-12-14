from prometheus_client import Counter, Histogram


# Счётчик общего количества запросов с меткой "status" (код ответа)
REQUEST_COUNT = Counter(
    "pseudonymizer_requests_total", "Total requests", ["status"]
)

# Гистограмма времени обработки запроса в секундах
REQUEST_LATENCY = Histogram(
    "pseudonymizer_request_latency_seconds", "Request latency"
)

# Счётчик запросов, требующих проверки человеком
NEEDS_REVIEW_COUNT = Counter(
    "pseudonymizer_needs_review_total", "Requests flagged for human review"
)
