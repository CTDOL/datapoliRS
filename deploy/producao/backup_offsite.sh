#!/usr/bin/env bash
# Backup off-site automatizado do Postgres de produção (R1). Roda na VPS, com o script chegando pelo stdin.
# Uso: ssh <vps> bash -s -- <pasta_da_vps> < deploy/producao/backup_offsite.sh
#
# Configuração fica SÓ na VPS, em <pasta_da_vps>/.backup.env (nunca no repositório):
#   BACKUP_DESTINO=<remoto rclone>:<caminho>     ex.: destino_s3:datapolirs-backups/prod
#   RCLONE_CONFIG=/caminho/rclone.conf           credencial do destino, fora do repo
#   BACKUP_RETENCAO_DIAS=30                      opcional, padrão 30
# O remoto rclone é configurado uma vez na VPS (rclone config). O script não guarda credencial.
#
# Falha fechada: qualquer erro aborta com código != 0. A última linha é a prova de conclusão.
set -euo pipefail
cd "$1"
COMPOSE="docker compose -f docker-compose.prod.yml --env-file .env.prod"

test -f .backup.env || { echo "Falta .backup.env na VPS: defina BACKUP_DESTINO e RCLONE_CONFIG." >&2; exit 1; }
set -a; . ./.backup.env; set +a
: "${BACKUP_DESTINO:?defina BACKUP_DESTINO no .backup.env}"
: "${RCLONE_CONFIG:?defina RCLONE_CONFIG no .backup.env}"
RETENCAO="${BACKUP_RETENCAO_DIAS:-30}"

command -v rclone >/dev/null || { echo "rclone não instalado na VPS." >&2; exit 1; }

ARQUIVO="datapolirs_$(date +%Y%m%d%H%M%S).dump"
LOCAL="$(mktemp -d)/$ARQUIVO"
trap 'rm -rf "$(dirname "$LOCAL")"' EXIT

# Dump em formato custom (-Fc), comprimido pelo próprio pg_dump. Mesmo comando do snapshot pré-deploy.
$COMPOSE exec -T postgres sh -c 'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc' < /dev/null > "$LOCAL"
test -s "$LOCAL" || { echo "Dump vazio: abortando, nada enviado." >&2; exit 1; }

# Envio e conferência: o tamanho no destino tem de bater com o local.
rclone copyto "$LOCAL" "$BACKUP_DESTINO/$ARQUIVO"
TAM_LOCAL=$(stat -c %s "$LOCAL")
TAM_REMOTO=$(rclone size --json "$BACKUP_DESTINO/$ARQUIVO" | sed -n 's/.*"bytes":\([0-9]*\).*/\1/p')
test "$TAM_LOCAL" = "$TAM_REMOTO" || { echo "Tamanho divergente após envio ($TAM_LOCAL x $TAM_REMOTO)." >&2; exit 1; }

# Retenção: apaga só cópias do próprio backup mais antigas que o prazo.
rclone delete "$BACKUP_DESTINO" --min-age "${RETENCAO}d" --include 'datapolirs_*.dump'

echo "BACKUP_OFFSITE_OK $ARQUIVO bytes=$TAM_LOCAL"
