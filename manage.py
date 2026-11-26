"""Tarefas administrativas: python manage.py set_admin_password"""
import getpass
import sys

from dotenv import load_dotenv

load_dotenv()

from app.config import ADMIN_USER  # noqa: E402
from app.database import Base, SessionLocal, engine  # noqa: E402
from app.models import AdminUser  # noqa: E402
from app.security import hash_password  # noqa: E402
from app.services.content import validate_password  # noqa: E402
from app.services.seed import seed_defaults  # noqa: E402


def set_admin_password() -> None:
    Base.metadata.create_all(bind=engine)
    password = getpass.getpass("Nova senha do administrador: ")
    confirm = getpass.getpass("Confirme a senha: ")
    if password != confirm:
        sys.exit("As senhas não coincidem.")
    error = validate_password(password)
    if error:
        sys.exit(error)
    with SessionLocal() as db:
        seed_defaults(db)
        user = db.query(AdminUser).filter(AdminUser.username == ADMIN_USER).first()
        if user is None:
            db.add(AdminUser(username=ADMIN_USER, password_hash=hash_password(password)))
        else:
            user.password_hash = hash_password(password)
        db.commit()
    print(f"Senha do usuário '{ADMIN_USER}' atualizada.")


if __name__ == "__main__":
    commands = {"set_admin_password": set_admin_password}
    if len(sys.argv) != 2 or sys.argv[1] not in commands:
        sys.exit(f"Uso: python manage.py [{' | '.join(commands)}]")
    commands[sys.argv[1]]()
