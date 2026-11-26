import secrets
import time

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.orm import Session

from app.content_defaults import CURIOSITY_CATEGORIES, FIELDS, GALLERY_CATEGORIES
from app.database import get_db
from app.models import AdminUser, Content, Curiosity, GalleryItem
from app.security import get_csrf_token, is_admin, valid_csrf, verify_password
from app.services.content import get_content, get_curiosities, get_gallery, grouped_fields
from app.templating import templates
from app.validation import ValidationError, clean_text, clean_url

router = APIRouter()

MAX_ATTEMPTS = 5
ATTEMPT_WINDOW = 900  # segundos
_failed_logins: dict[str, list[float]] = {}  # por IP; em produção, use Redis ou o Nginx
LONG_TEXT_LIMIT = 3000


def _too_many_attempts(ip: str) -> bool:
    now = time.time()
    recent = [t for t in _failed_logins.get(ip, []) if now - t < ATTEMPT_WINDOW]
    _failed_logins[ip] = recent
    return len(recent) >= MAX_ATTEMPTS


def _flash(request: Request, message: str, ok: bool = True) -> None:
    request.session["flash"] = {"msg": message, "ok": ok}


def _redirect(url: str) -> RedirectResponse:
    return RedirectResponse(url, status_code=303)


async def _checked_form(request: Request):
    """Devolve o formulário somente se o usuário for admin e o CSRF for válido."""
    form = await request.form()
    if not is_admin(request) or not valid_csrf(request, form.get("csrf")):
        return None
    return form


@router.get("/login", response_class=HTMLResponse)
def login_form(request: Request):
    if is_admin(request):
        return _redirect("/admin")
    return templates.TemplateResponse(
        request, "admin/login.html",
        {"request": request, "csrf": get_csrf_token(request), "error": None},
    )


@router.post("/login", response_class=HTMLResponse)
async def login(request: Request, db: Session = Depends(get_db)):
    form = await request.form()
    ip = request.client.host if request.client else "unknown"

    def error_page(message: str, status: int = 400):
        return templates.TemplateResponse(
            request, "admin/login.html",
            {"request": request, "csrf": get_csrf_token(request), "error": message},
            status_code=status,
        )

    if not valid_csrf(request, form.get("csrf")):
        return error_page("Sessão expirada. Tente novamente.")
    if _too_many_attempts(ip):
        return error_page("Muitas tentativas. Aguarde alguns minutos.", status=429)

    username = str(form.get("username", "")).strip()[:64]
    password = str(form.get("password", ""))[:200]
    user = db.query(AdminUser).filter(AdminUser.username == username).first()
    if user is None or not verify_password(password, user.password_hash):
        _failed_logins.setdefault(ip, []).append(time.time())
        return error_page("Usuário ou senha inválidos.", status=401)

    # Renova a sessão após o login (evita fixação de sessão).
    request.session.clear()
    request.session["admin_user"] = user.username
    request.session["csrf"] = secrets.token_urlsafe(32)
    return _redirect("/admin")


@router.post("/logout")
async def logout(request: Request):
    form = await request.form()
    if valid_csrf(request, form.get("csrf")):
        request.session.clear()
    return _redirect("/admin/login")


@router.get("", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    if not is_admin(request):
        return _redirect("/admin/login")
    return templates.TemplateResponse(
        request, "admin/dashboard.html",
        {
            "request": request,
            "csrf": get_csrf_token(request),
            "groups": grouped_fields(),
            "values": get_content(db),
            "gallery": get_gallery(db, published_only=False),
            "curiosities": get_curiosities(db, published_only=False),
            "gallery_categories": GALLERY_CATEGORIES,
            "curiosity_categories": CURIOSITY_CATEGORIES,
            "flash": request.session.pop("flash", None),
        },
    )


@router.post("/content")
async def save_content(request: Request, db: Session = Depends(get_db)):
    form = await _checked_form(request)
    if form is None:
        return _redirect("/admin/login")

    updates: dict[str, str] = {}
    errors: list[str] = []
    for key, _group, kind, label, _default in FIELDS:
        raw = form.get(f"c:{key}", "")
        try:
            if kind in ("url", "image"):
                updates[key] = clean_url(raw, label=label)
            else:
                limit = LONG_TEXT_LIMIT if kind == "long" else 200
                updates[key] = clean_text(raw, max_len=limit, label=label)
        except ValidationError as exc:
            errors.append(str(exc))

    if errors:
        _flash(request, " ".join(errors), ok=False)
        return _redirect("/admin#conteudo")

    for key, value in updates.items():
        row = db.get(Content, key)
        if row is None:
            db.add(Content(key=key, value=value))
        else:
            row.value = value
    db.commit()
    _flash(request, "Conteúdo salvo.")
    return _redirect("/admin#conteudo")


@router.post("/gallery")
async def add_gallery_item(request: Request, db: Session = Depends(get_db)):
    form = await _checked_form(request)
    if form is None:
        return _redirect("/admin/login")
    try:
        image_url = clean_url(form.get("image_url"), required=True, label="Endereço da imagem")
        caption = clean_text(form.get("caption"), max_len=200, required=True, label="Legenda")
        category = str(form.get("category", ""))
        if category not in GALLERY_CATEGORIES:
            raise ValidationError("Categoria inválida.")
        position = max(0, min(int(form.get("position") or 0), 9999))
    except (ValidationError, ValueError) as exc:
        _flash(request, str(exc), ok=False)
        return _redirect("/admin#galeria")

    db.add(GalleryItem(image_url=image_url, caption=caption, category=category, position=position))
    db.commit()
    _flash(request, "Imagem adicionada à galeria.")
    return _redirect("/admin#galeria")


@router.post("/gallery/{item_id}/toggle")
async def toggle_gallery_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    form = await _checked_form(request)
    if form is None:
        return _redirect("/admin/login")
    item = db.get(GalleryItem, item_id)
    if item:
        item.published = not item.published
        db.commit()
    return _redirect("/admin#galeria")


@router.post("/gallery/{item_id}/delete")
async def delete_gallery_item(item_id: int, request: Request, db: Session = Depends(get_db)):
    form = await _checked_form(request)
    if form is None:
        return _redirect("/admin/login")
    item = db.get(GalleryItem, item_id)
    if item:
        db.delete(item)
        db.commit()
    _flash(request, "Imagem removida.")
    return _redirect("/admin#galeria")


@router.post("/curiosities")
async def add_curiosity(request: Request, db: Session = Depends(get_db)):
    form = await _checked_form(request)
    if form is None:
        return _redirect("/admin/login")
    try:
        title = clean_text(form.get("title"), max_len=120, required=True, label="Título")
        text = clean_text(form.get("text"), max_len=600, required=True, label="Texto")
        source = clean_text(form.get("source"), max_len=200, required=True, label="Fonte")
        category = str(form.get("category", ""))
        if category not in CURIOSITY_CATEGORIES:
            raise ValidationError("Categoria inválida.")
    except ValidationError as exc:
        _flash(request, str(exc), ok=False)
        return _redirect("/admin#curiosidades")

    db.add(Curiosity(title=title, text=text, source=source, category=category))
    db.commit()
    _flash(request, "Curiosidade adicionada.")
    return _redirect("/admin#curiosidades")


@router.post("/curiosities/{item_id}/toggle")
async def toggle_curiosity(item_id: int, request: Request, db: Session = Depends(get_db)):
    form = await _checked_form(request)
    if form is None:
        return _redirect("/admin/login")
    item = db.get(Curiosity, item_id)
    if item:
        item.published = not item.published
        db.commit()
    return _redirect("/admin#curiosidades")


@router.post("/curiosities/{item_id}/delete")
async def delete_curiosity(item_id: int, request: Request, db: Session = Depends(get_db)):
    form = await _checked_form(request)
    if form is None:
        return _redirect("/admin/login")
    item = db.get(Curiosity, item_id)
    if item:
        db.delete(item)
        db.commit()
    _flash(request, "Curiosidade removida.")
    return _redirect("/admin#curiosidades")
