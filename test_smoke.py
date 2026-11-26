import re


PUBLIC_PAGES = [
    "/",
    "/conheca-paraisopolis",
    "/cultura",
    "/escola-paulo-freire",
    "/galeria",
    "/curiosidades",
]


def test_public_pages_render(client):
    for path in PUBLIC_PAGES:
        response = client.get(path)
        assert response.status_code == 200, path
        assert "<title>" in response.text, path


def test_home_has_required_copy(client):
    html = client.get("/").text
    assert "PARAISÓPOLIS: UMA COMUNIDADE, MILHARES DE HISTÓRIAS." in html
    assert "Explorar Paraisópolis" in html
    assert "Conhecer a Escola" in html


def test_school_section_title(client):
    assert "EDUCAÇÃO QUE TRANSFORMA O FUTURO." in client.get("/escola-paulo-freire").text


def test_404_is_custom(client):
    response = client.get("/pagina-que-nao-existe")
    assert response.status_code == 404


def test_robots_and_sitemap(client):
    robots = client.get("/robots.txt").text
    assert "Disallow: /admin" in robots
    sitemap = client.get("/sitemap.xml")
    assert "sitemaps.org/schemas/sitemap/0.9" in sitemap.text
    assert "/escola-paulo-freire" in sitemap.text


def test_admin_requires_login(client):
    response = client.get("/admin", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers["location"] == "/admin/login"


def test_login_rejects_bad_password(client):
    page = client.get("/admin/login").text
    token = re.search(r'name="csrf" value="([^"]+)"', page).group(1)
    response = client.post(
        "/admin/login",
        data={"csrf": token, "username": "admin", "password": "errada"},
    )
    assert response.status_code == 401


def test_login_and_edit_content(client):
    page = client.get("/admin/login").text
    token = re.search(r'name="csrf" value="([^"]+)"', page).group(1)
    response = client.post(
        "/admin/login",
        data={"csrf": token, "username": "admin", "password": "senha-de-teste-123"},
        follow_redirects=False,
    )
    assert response.status_code == 303

    dash = client.get("/admin").text
    token = re.search(r'name="csrf" value="([^"]+)"', dash).group(1)
    response = client.post(
        "/admin/content",
        data={"csrf": token, "c:home.title": "NOVO TÍTULO DE TESTE"},
        follow_redirects=False,
    )
    assert response.status_code == 303
    assert "NOVO TÍTULO DE TESTE" in client.get("/").text


def test_rejects_javascript_urls(client):
    from app.validation import ValidationError, clean_url

    for bad in ["javascript:alert(1)", "//evil.com/x", "ftp://x"]:
        try:
            clean_url(bad)
        except ValidationError:
            continue
        raise AssertionError(f"URL aceita indevidamente: {bad}")
