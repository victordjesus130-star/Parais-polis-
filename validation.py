import re

URL_RE = re.compile(r"^(https?://[^\s]+|/static/[^\s]*|/(?!/)[^\s]*)$")


class ValidationError(ValueError):
    pass


def clean_text(value, *, max_len: int, required: bool = False, label: str = "Campo") -> str:
    value = (value or "").strip()
    if required and not value:
        raise ValidationError(f"{label} é obrigatório.")
    if len(value) > max_len:
        raise ValidationError(f"{label} excede o limite de {max_len} caracteres.")
    return value


def clean_url(value, *, required: bool = False, label: str = "Link") -> str:
    value = (value or "").strip()
    if not value:
        if required:
            raise ValidationError(f"{label} é obrigatório.")
        return ""
    if len(value) > 500 or not URL_RE.match(value):
        raise ValidationError(f"{label} inválido: use um endereço https://… ou um caminho que começa com /.")
    return value
