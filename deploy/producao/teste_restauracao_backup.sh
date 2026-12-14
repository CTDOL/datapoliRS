#!/usr/bin/env bash
# Teste de restauração do backup off-site (R1). Restaura um .dump num Postgres descartável, em 127.0.0.1,
# e confere contagens mínimas. Nunca toca o banco de produção.
# Uso: teste_restauracao_backup.sh <arquivo.dump> [minimo_tabelas=50]
#
# Roda em qualquer máquina com Docker (a VPS ou o operador). Documentado em docs/03_SUSTENTACAO/BACKUP_OFFSITE.md.
set -euo pipefail
DUMP="$1"
MINIMO_TABELAS="${2:-50}"
test -s "$DUMP" || { echo "Arquivo de backup vazio ou ausente." >&2; exit 1; }

NOME="datapoli_restore_teste_$$"
PORTA="${PORTA_TESTE:-55432}"
SENHA="$(head -c 16 /dev/urandom | base64 | tr -dc 'A-Za-z0-9' | head -c 20)"

cleanup() { docker rm -f "$NOME" >/dev/null 2>&1 || true; }
trap cleanup EXIT

docker run -d --name "$NOME" -e POSTGRES_PASSWORD="$SENHA" -e POSTGRES_USER=restore -e POSTGRES_DB=restore \
  -p "127.0.0.1:${PORTA}:5432" imresamu/postgis:16-3.4 >/dev/null

for _ in $(seq 1 60); do
  docker exec "$NOME" pg_isready -h 127.0.0.1 -U restore >/dev/null 2>&1 && break
  sleep 2
done

docker cp "$DUMP" "$NOME:/tmp/backup.dump"
docker exec -e PGPASSWORD="$SENHA" "$NOME" pg_restore -h 127.0.0.1 -U restore -d restore --no-owner /tmp/backup.dump

TABELAS=$(docker exec "$NOME" psql -h 127.0.0.1 -U restore -d restore -tAc \
  "SELECT count(*) FROM information_schema.tables WHERE table_schema='public';")
LIDERANCAS=$(docker exec "$NOME" psql -h 127.0.0.1 -U restore -d restore -tAc \
  "SELECT count(*) FROM information_schema.tables WHERE table_name='tb_gabinete_liderancas';")

test "$TABELAS" -ge "$MINIMO_TABELAS" || { echo "Restauração incompleta: $TABELAS tabelas (mínimo $MINIMO_TABELAS)." >&2; exit 1; }
test "$LIDERANCAS" = "1" || { echo "Tabela de lideranças ausente após restauração." >&2; exit 1; }

echo "RESTAURACAO_OK tabelas=$TABELAS"
