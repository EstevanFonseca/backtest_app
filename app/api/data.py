from fastapi import APIRouter

router = APIRouter()

@router.post("/update")
def update_data():
    """Endpoint para atualizar dados de mercado."""
    return {"status": "data updated"}