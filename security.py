import secrets

import bcrypt


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8")


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode("utf-8"), password_hash.encode("utf-8"))
    except ValueError:
        return False


def get_csrf_token(request) -> str:
    token = request.session.get("csrf")
    if not token:
        token = secrets.token_urlsafe(32)
        request.session["csrf"] = token
    return token


def valid_csrf(request, token) -> bool:
    expected = request.session.get("csrf")
    return bool(expected and token) and secrets.compare_digest(expected, str(token))


def is_admin(request) -> bool:
    return bool(request.session.get("admin_user"))
