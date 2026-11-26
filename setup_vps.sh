#!/usr/bin/env bash
# Instalação inicial em Ubuntu/Debian. Execute como root, a partir da pasta do projeto copiada para /srv/paraisopolis/app.
set -euo pipefail

APP=/srv/paraisopolis
apt-get update
apt-get install -y python3 python3-venv python3-pip nginx sqlite3 certbot python3-certbot-nginx

id -u www-data >/dev/null 2>&1 || true
mkdir -p "$APP/backups" "$APP/app/data"
python3 -m venv "$APP/venv"
"$APP/venv/bin/pip" install --upgrade pip
"$APP/venv/bin/pip" install -r "$APP/app/requirements.txt"

if [ ! -f "$APP/app/.env" ]; then
  cp "$APP/app/.env.example" "$APP/app/.env"
  echo "Crie $APP/app/.env com SECRET_KEY e ADMIN_PASSWORD reais antes de iniciar."
fi

chown -R www-data:www-data "$APP"
cp "$APP/app/deploy/paraisopolis.service" /etc/systemd/system/
systemctl daemon-reload
systemctl enable paraisopolis
echo "Instalação concluída. Próximos passos no README (HTTPS e Nginx)."
