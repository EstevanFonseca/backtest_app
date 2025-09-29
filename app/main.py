from fastapi import FastAPI
from app.api import backtests, data, health
from app.core.logging_config import setup_logging
import logging

# Configura logging estruturado
setup_logging()

app = FastAPI(title="Backtest API", version="0.1.0")

# Inclui as rotas
app.include_router(backtests.router, prefix="/backtests", tags=["Backtests"])
app.include_router(data.router, prefix="/data", tags=["Data"])
app.include_router(health.router, prefix="/health", tags=["Health"])

@app.get("/")
def root():
    logging.info("Endpoint raiz chamado", extra={"endpoint": "/", "custom_field": "API online"})
    return {"message": "API de Backtests online 🚀"}
