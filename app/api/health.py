from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def health_check():
    """Healthcheck endpoint."""
    return {"status": "ok"}