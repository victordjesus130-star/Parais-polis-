#!/usr/bin/env bash
# Backup seguro do SQLite (usa a API .backup, segura mesmo com o site no ar).
# Uso manual:  ./deploy/backup_sqlite.sh
# Cron diário às 03:00:  0 3 * * * /srv/paraisopolis/app/deploy/backup_sqlite.sh
set -euo pipefail

APP_DIR="${APP_DIR:-/srv/paraisopolis/app}"
BACKUP_DIR="${BACKUP_DIR:-/srv/paraisopolis/backups}"
KEEP_DAYS="${KEEP_DAYS:-14}"
DB="$APP_DIR/data/paraisopolis.db"

mkdir -p "$BACKUP_DIR"
STAMP="$(date +%Y%m%d-%H%M%S)"
OUT="$BACKUP_DIR/paraisopolis-$STAMP.db"

sqlite3 "$DB" ".backup '$OUT'"
gzip "$OUT"
find "$BACKUP_DIR" -name 'paraisopolis-*.db.gz' -mtime +"$KEEP_DAYS" -delete

echo "Backup criado: $OUT.gz"
