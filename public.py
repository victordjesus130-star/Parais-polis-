import json

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, PlainTextResponse, Response
from sqlalchemy.orm import Session

from app.config import SITE_URL
from app.database import get_db
from app.services.content import get_content, get_curiosities, get_gallery
from app.templating import templates

router = APIRouter()

PAGES = ["/", "/conheca-paraisopolis", "/cultura", "/escola-paulo-freire", "/galeria", "/curiosidades"]


def _gallery_json(items) -> str:
    data = [
        {"image_url": i.image_url, "caption": i.caption, "category": i.category}
        for i in items
    ]
    # Impede que um "</script>" digitado no painel quebre a página.
    return json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")


def render(request: Request, db: Session, template: str, active: str, **extra) -> HTMLResponse:
    context = {"request": request, "c": get_content(db), "active": active, **extra}
    return templates.TemplateResponse(request, template, context)


@router.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    return render(request, db, "index.html", "home", preview=get_gallery(db)[:6])


@router.get("/conheca-paraisopolis", response_class=HTMLResponse)
def about(request: Request, db: Session = Depends(get_db)):
    return render(request, db, "about.html", "about")


@router.get("/cultura", response_class=HTMLResponse)
def culture(request: Request, db: Session = Depends(get_db)):
    return render(request, db, "culture.html", "culture", preview=get_gallery(db)[:4])


@router.get("/escola-paulo-freire", response_class=HTMLResponse)
def school(request: Request, db: Session = Depends(get_db)):
    return render(request, db, "school.html", "school")


@router.get("/galeria", response_class=HTMLResponse)
def gallery(request: Request, db: Session = Depends(get_db)):
    items = get_gallery(db)
    categories = sorted({i.category for i in items})
    return render(request, db, "gallery.html", "gallery",
                  items=items, categories=categories, gallery_json=_gallery_json(items))


@router.get("/curiosidades", response_class=HTMLResponse)
def curiosities(request: Request, db: Session = Depends(get_db)):
    return render(request, db, "curiosities.html", "curiosities", items=get_curiosities(db))


@router.get("/robots.txt", response_class=PlainTextResponse)
def robots():
    return f"User-agent: *\nAllow: /\nDisallow: /admin\n\nSitemap: {SITE_URL}/sitemap.xml\n"


@router.get("/sitemap.xml")
def sitemap():
    urls = "".join(f"<url><loc>{SITE_URL}{path}</loc></url>" for path in PAGES)
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"{urls}</urlset>"
    )
    return Response(content=xml, media_type="application/xml")
