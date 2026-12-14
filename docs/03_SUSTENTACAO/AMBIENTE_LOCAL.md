---
tags: [ "datapolirs", "sustentacao", "ambiente-local", "docker" ]
status: Ativo
versao: 1.0.0
fonte_historica: "Cofre: DATAPOLIRS/DOC_OF-datapolirs/DOC_005_Playbook_Infra_Docker.md (v3.10.0)"
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Ambiente Local (DEV e HML)

> [!tldr] Resumo Executivo
> - DEV sobe com `make dev-up` em `127.0.0.1:3000` (web) e `127.0.0.1:8000` (API).
> - HML é o espelho local do `dev` em `127.0.0.1:8080` / `8081`, usando o mesmo banco e Redis do DEV.
> - Conferido contra `Makefile`, `docker-compose.yml` e `docker-compose.hml.yml` em `dev` @ `08008eb`.

---

## 1. Regras de confinamento (ADR global 035/036)

- Todo bind de porta DEVE usar `127.0.0.1`. Bind em `0.0.0.0` no host NÃO DEVE existir.
- Compose de desenvolvimento usa `restart: "no"`.
- Dependências e dados usam volumes nomeados (`datapolirs_postgres_non_prod_data`, `datapolirs_redis_non_prod_data`, `datapolirs_frontend_node_data`, `datapolirs_frontend_next_data`, `datapolirs_geoip_data`).

---

## 2. Subir do zero (menos de 15 minutos)

```bash
cp .env.example .env          # preencher os valores; nunca commitar o .env
make dev-up                   # postgres, redis, mailpit, geoipupdate, api, etl-worker, frontend
# a API aplica "alembic upgrade head" no boot do DEV
make etl-municipios           # malha dos 497 municípios (PostGIS)
make etl-tse ano=2022         # votação do pleito
make etl-comparecimento ano=2022
```

| Serviço | Endereço local |
| :--- | :--- |
| Web (Next.js) | `http://127.0.0.1:3000` (redireciona para `/login`) |
| API (FastAPI) | `http://127.0.0.1:8000/docs` e `/health` |
| Mailpit | `http://127.0.0.1:8025` (SMTP `127.0.0.1:1025`) |
| PostgreSQL | `127.0.0.1:5432` (`make db-shell`) |
| Redis | `127.0.0.1:6379` |

Variáveis obrigatórias: ver `.env.example`. As críticas são `SECRET_KEY`, `DATABASE_URL`, `REDIS_URL`, `ADMIN_*`, `BALCAO_CPF_HMAC_KEY` e `CONTATOS_CHAVE_CIFRA` (a API não sobe fora de dev/test sem elas) e `GEOIPUPDATE_*`.

---

## 3. Testes

```bash
make test                     # recria o banco datapoli_test, aplica todas as migrações e roda o pytest
(cd frontend && npm ci && npm run lint && npm test)   # ESLint + Vitest
(cd frontend && npx playwright test)                  # E2E local
```

- Os testes do backend usam banco próprio (`datapoli_test`) e o banco 15 do Redis. Nunca o `datapoli_db`.
- Teste negativo novo só vale depois de visto falhando com a proteção quebrada de propósito (Regra 12.4). Restaurar com `git checkout -- <arquivo>` e conferir com `git diff --quiet`.

---

## 4. Migrações

```bash
make migration msg="descricao_curta"   # cria a revisão Alembic
make migrate                           # aplica até o head
```

Mudança destrutiva segue Expand → Transition → Contract. Uma migração aplicada no DEV também afeta o HML, porque o banco é o mesmo (ADR 043 §4).

---

## 5. HML local (espelho do `dev`)

1. O DEV precisa estar no ar (o HML usa o Postgres, o Redis e o ETL dele).
2. Promoção: `git push origin origin/dev:refs/heads/hml`.
3. Os contêineres do HML sobem de uma **worktree separada** (ex.: `../datapoliRS-hml`), em detached HEAD no SHA promovido, nunca da pasta do DEV (ADR 043 §6).
4. `make hml-up` / `make hml-down`. Se mudou só código, reiniciar a `api_hml`; se mudou dependência, subir com `--build`.

Para DEV e HML juntos: `make all-up` / `make all-down`.

---

## 6. Base local com dados de produção

`make sync-db-from-prd` copia o banco de produção com sanitização LGPD (`scripts/sync_db_non_prod.sh`). Exige acesso do operador à VPS. A IA NÃO DEVE rodar esse alvo sem ordem nominal.
