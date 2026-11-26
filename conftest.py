import os
import tempfile

# Variáveis precisam existir antes de importar a aplicação.
_tmp = tempfile.mkdtemp()
os.environ.setdefault("SECRET_KEY", "test-secret-key-with-enough-length-123456")
os.environ["DATABASE_URL"] = f"sqlite:///{_tmp}/test.db"
os.environ["ADMIN_PASSWORD"] = "senha-de-teste-123"
os.environ["SITE_URL"] = "http://testserver"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402


@pytest.fixture()
def client():
    with TestClient(app) as c:
        yield c
