import time
import uuid

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from .schemas import ErrorResponse, PseudonymizeRequest, PseudonymizeResponse
from .validation import ensure_text_length
from ..configs.config import settings
from ..service.model import NERModel
from ..service.preprocessing import TextPreprocessor
from ..service.tokenizer import Tokenizer
from ..core.metrics import NEEDS_REVIEW_COUNT, REQUEST_COUNT, REQUEST_LATENCY

app = FastAPI(title="PII Pseudonymizer", version=settings.model_version)

preprocessor = TextPreprocessor()
model = NERModel()


@app.middleware("http")
async def add_metrics(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    latency = time.time() - start
    REQUEST_LATENCY.observe(latency)
    REQUEST_COUNT.labels(status=response.status_code).inc()
    return response


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=ErrorResponse(
            error={"code": "INTERNAL_ERROR", "message": str(exc)}
        ).model_dump(),
    )


@app.post("/v1/anonymize", response_model=PseudonymizeResponse)
async def anonymize(payload: PseudonymizeRequest):
    request_id = str(uuid.uuid4())

    if not payload.text.strip():
        raise HTTPException(
            status_code=422,
            detail={
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": "Empty text",
                }
            },
        )

    text = preprocessor.normalize(payload.text)
    if not text:
        raise HTTPException(
            status_code=422,
            detail={"error": {"code": "VALIDATION_ERROR", "message": "Empty text"}},
        )
    
    ensure_text_length(text)

    # Разбиваем на фрагменты (передаём токенизатор модели, если доступен)
    chunks = preprocessor.split_into_chunks(
        text,
        max_tokens=512,
        overlap_tokens=64,
        tokenizer=model.pipe.tokenizer,
    )

    # Получаем сущности по всем фрагментам
    entities = model.predict_chunks(chunks)

    # Проверка ПДн в конце текста (дополнительный проход по последним 512 токенам)
    # уже включена в разбиение, так как последний фрагмент всегда обрабатывается.

    needs_review = any(
        e["confidence"] < settings.confidence_threshold for e in entities
    )
    if needs_review:
        NEEDS_REVIEW_COUNT.inc()

    tokenizer = Tokenizer(mode=payload.mode)
    pseudonymized_text, token_map = tokenizer.apply(text, entities)

    return PseudonymizeResponse(
        pseudonymized_text=pseudonymized_text,
        entities_found=entities,
        needs_human_review=needs_review,
        token_map=token_map if payload.mode == "anonymize" else None,
        model_version=settings.model_version,
        request_id=request_id,
    )



@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/ready")
async def ready():
    if getattr(model, "pipe", None) is None:
        raise HTTPException(
            status_code=503,
            detail={"error": {"code": "SERVICE_UNAVAILABLE", "message": "Model is not loaded"}},
        )
    return {"status": "yes", "model_version": settings.model_version}
