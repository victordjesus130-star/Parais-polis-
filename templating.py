import datetime

from fastapi.templating import Jinja2Templates

from app.config import BASE_DIR, SITE_URL

templates = Jinja2Templates(directory=str(BASE_DIR / "app" / "templates"))
templates.env.globals["site_url"] = SITE_URL
templates.env.globals["now_year"] = datetime.date.today().year
templates.env.globals["NAV"] = [
    ("/", "Início", "home"),
    ("/conheca-paraisopolis", "Conheça", "about"),
    ("/cultura", "Cultura", "culture"),
    ("/escola-paulo-freire", "Escola", "school"),
    ("/galeria", "Galeria", "gallery"),
    ("/curiosidades", "Curiosidades", "curiosities"),
]
