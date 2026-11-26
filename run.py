"""Inicia o servidor Uvicorn. Configuração via variáveis de ambiente (.env)."""
import os

import uvicorn
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    debug = os.getenv("DEBUG", "false").lower() == "true"
    uvicorn.run(
        "app.main:app",
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "8000")),
        # Com reload, use apenas em desenvolvimento (workers ignorados).
        workers=None if debug else int(os.getenv("WORKERS", "2")),
        reload=debug,
        proxy_headers=True,
        forwarded_allow_ips=os.getenv("FORWARDED_ALLOW_IPS", "127.0.0.1"),
    )
