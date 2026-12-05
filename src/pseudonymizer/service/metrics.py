from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter(
    "pseudonymizer_requests_total", "Total requests", ["status"]
)
REQUEST_LATENCY = Histogram(
    "pseudonymizer_request_latency_seconds", "Request latency"
)
NEEDS_REVIEW_COUNT = Counter(
    "pseudonymizer_needs_review_total", "Requests flagged for human review"
)
