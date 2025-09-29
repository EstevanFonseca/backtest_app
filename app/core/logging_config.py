import logging
import sys
import json
from pythonjsonlogger import jsonlogger


def setup_logging():
    """
    Configura o logging para usar JSON estruturado.
    """
    logHandler = logging.StreamHandler(sys.stdout)

    formatter = jsonlogger.JsonFormatter(
        fmt="%(asctime)s %(levelname)s %(name)s %(message)s",
        json_ensure_ascii=False
    )
    logHandler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    root_logger.addHandler(logHandler)

    # Exemplo: desativar logs duplicados do uvicorn
    logging.getLogger("uvicorn.access").handlers.clear()
    logging.getLogger("uvicorn.error").handlers.clear()

    logging.getLogger("uvicorn.access").addHandler(logHandler)
    logging.getLogger("uvicorn.error").addHandler(logHandler)

    logging.info("✅ Logging configurado com JSON estruturado")
