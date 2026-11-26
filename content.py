from sqlalchemy.orm import Session

from app.content_defaults import FIELDS
from app.models import Content, Curiosity, GalleryItem


def get_content(db: Session) -> dict[str, str]:
    """Valores atuais do banco, com o padrão como fallback."""
    values = {key: default for key, _g, _k, _l, default in FIELDS}
    for row in db.query(Content).all():
        if row.key in values:
            values[row.key] = row.value
    return values


def grouped_fields() -> dict[str, list[tuple[str, str, str]]]:
    groups: dict[str, list[tuple[str, str, str]]] = {}
    for key, group, kind, label, _default in FIELDS:
        groups.setdefault(group, []).append((key, label, kind))
    return groups


def get_gallery(db: Session, category: str | None = None, published_only: bool = True) -> list[GalleryItem]:
    query = db.query(GalleryItem)
    if published_only:
        query = query.filter(GalleryItem.published.is_(True))
    if category:
        query = query.filter(GalleryItem.category == category)
    return query.order_by(GalleryItem.position, GalleryItem.id).all()


def get_curiosities(db: Session, published_only: bool = True) -> list[Curiosity]:
    query = db.query(Curiosity)
    if published_only:
        query = query.filter(Curiosity.published.is_(True))
    return query.order_by(Curiosity.position, Curiosity.id).all()


def validate_password(password: str) -> str | None:
    """Retorna mensagem de erro, ou None se a senha for aceitável."""
    if len(password) < 12:
        return "A senha precisa ter no mínimo 12 caracteres."
    if len(password.encode("utf-8")) > 72:
        return "A senha excede 72 bytes (limite do bcrypt)."
    return None
