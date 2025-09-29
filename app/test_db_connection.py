import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()  

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("❌ DATABASE_URL is not set in .env")

engine = create_engine(DATABASE_URL)

try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version();"))
        version = result.scalar()
        print(f"✅ Conectado ao Postgres com sucesso!")
        print(f"Versão do banco: {version}")
except Exception as e:
    print(f"❌ Erro ao conectar: {e}")
