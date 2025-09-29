"""
Serviço responsável por buscar e armazenar dados de preços.
Usa Yahoo Finance (yfinance) e insere no banco via SQLAlchemy.
"""
import yfinance as yf

def fetch_ohlcv(symbol: str, start: str, end: str):
    # TODO: implementar fetch via yfinance
    pass

def store_prices(symbol: str, df):
    # TODO: implementar persistência no banco
    pass
