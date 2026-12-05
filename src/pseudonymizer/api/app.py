import time
import uuid
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from .schemas import PseudonymizeRequest, PseudonymizeResponse, ErrorResponse
from ..configs.config import settings
from ..service.preprocessing import TextPreprocessor
from ..service.model import NERModel
from ..service.tokenizer import Tokenizer
from ..core.metrics import REQUEST_COUNT, REQUEST_LATENCY, NEEDS_REVIEW_COUNT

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


@app.post("/v1/pseudonymize", response_model=PseudonymizeResponse)
async def pseudonymize(payload: PseudonymizeRequest):
    request_id = str(uuid.uuid4())

    if not payload.text.strip():
        raise HTTPException(
            status_code=422,
            detail={"error": {"code": "VALIDATION_ERROR", "message": "Empty text"}},
        )

    text = preprocessor.normalize(payload.text)
    entities = model.predict(text)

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
        token_map=token_map if payload.mode == "pseudonymize" else None,
        model_version=settings.model_version,
        request_id=request_id,
    )


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/ready")
async def ready():
    return {"status": "ready"}
