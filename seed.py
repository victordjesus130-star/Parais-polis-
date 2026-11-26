import logging

from sqlalchemy.orm import Session

from app.config import ADMIN_PASSWORD, ADMIN_USER
from app.content_defaults import DEFAULT_CURIOSITIES, FIELDS
from app.models import AdminUser, Content, Curiosity
from app.security import hash_password
from app.services.content import validate_password

log = logging.getLogger(__name__)


def seed_defaults(db: Session) -> None:
    """Insere apenas o que falta. Não sobrescreve edições feitas no painel."""
    existing = {key for (key,) in db.query(Content.key).all()}
    for key, _group, _kind, _label, default in FIELDS:
        if key not in existing:
            db.add(Content(key=key, value=default))

    if db.query(Curiosity.id).first() is None:
        for position, (title, text, source, category) in enumerate(DEFAULT_CURIOSITIES):
            db.add(Curiosity(title=title, text=text, source=source, category=category, position=position))

    if db.query(AdminUser.id).first() is None:
        if ADMIN_PASSWORD and validate_password(ADMIN_PASSWORD) is None:
            db.add(AdminUser(username=ADMIN_USER, password_hash=hash_password(ADMIN_PASSWORD)))
        else:
            log.warning(
                "Nenhum administrador criado. Defina ADMIN_PASSWORD (12+ caracteres) no .env "
                "ou rode: python manage.py set_admin_password"
            )
    db.commit()
