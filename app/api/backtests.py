from fastapi import APIRouter

router = APIRouter()

@router.post("/run")
def run_backtest():
    """Endpoint para iniciar execução de backtest."""
    return {"status": "running"}