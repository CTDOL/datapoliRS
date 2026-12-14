---
tags: [ "datapolirs", "arquitetura", "c4-model" ]
status: Ativo
versao: 1.0.0
fonte_historica: "Cofre: DATAPOLIRS/DOC_OF-datapolirs/DOC_001_Visao_Geral_e_C4_Arquitetura.md (v4.5.0), DOC_005 e DOC_003"
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Arquitetura (C4 Níveis 1 e 2)

> [!tldr] Resumo Executivo
> - Monorepo com `backend/` (FastAPI), `frontend/` (Next.js), `etl/` (worker de cargas do TSE) e `deploy/` (scripts remotos).
> - Em produção, o gateway Nginx da VPS é a única borda. O compose do projeto não publica portas.
> - Conferido contra `docker-compose*.yml`, Dockerfiles e `frontend/package.json` em `dev` @ `08008eb`.

---

## 1. Nível 1 — Contexto

```mermaid
flowchart TD
    U["Usuários do gabinete<br/>(admin, operador, leitor)"]
    SA["Super-admin<br/>da plataforma"]
    CID["Cidadão<br/>(portal público do Balcão)"]
    GW["Gateway Nginx da VPS<br/>(TLS, 80/443)"]
    SYS["DataPoliRS<br/>(web + API + worker)"]
    TSE["TSE<br/>(dados abertos, DivulgaCandContas)"]
    LEG["Bases legislativas<br/>(ALRS, Câmara, Senado)"]
    MAP["Mapas<br/>(malha IBGE, basemap Esri)"]
    MM["MaxMind GeoLite2<br/>(base local de GeoIP)"]

    U --> GW
    SA --> GW
    CID --> GW
    GW --> SYS
    SYS --> TSE
    SYS --> LEG
    SYS ~~~ MAP
    SYS --> MM
```

---

## 2. Nível 2 — Contêineres

```mermaid
flowchart TD
    GW["Gateway Nginx da VPS<br/>(fora deste repositório)"]
    FE["frontend<br/>Next.js 16.3 · React 19<br/>Leaflet · shadcn/ui"]
    API["api<br/>FastAPI · Python 3.11<br/>SQLAlchemy 2 · Alembic"]
    ETL["etl-worker<br/>Python 3.11 · DuckDB<br/>fila tb_job_etl"]
    PG["postgres<br/>PostgreSQL 16 + PostGIS 3.4"]
    RD["redis<br/>Redis 7 (cache, rate limit, fila)"]
    GEO["geoipupdate<br/>(base GeoLite2 em volume ro)"]

    GW -->|"app: /"| FE
    GW -->|"api: /"| API
    FE -->|"rewrite same-origin<br/>/api/* e /uploads/*"| API
    API --> PG
    API --> RD
    ETL --> PG
    ETL --> RD
    GEO -.->|"volume"| API
```

| Contêiner | Imagem de produção | Observação |
| :--- | :--- | :--- |
| `frontend` | `ghcr.io/ctdol/datapolirs-frontend:${RELEASE_TAG}` | Next.js standalone; `API_INTERNAL_URL` entra em build-time |
| `api` | `ghcr.io/ctdol/datapolirs-api:${RELEASE_TAG}` | Em produção a migração roda no `pull_up.sh`, não no boot |
| `etl-worker` | `ghcr.io/ctdol/datapolirs-etl:${RELEASE_TAG}` | Consome a fila de cargas (ADR 033) |
| `postgres` | `imresamu/postgis:16-3.4` | Imagem multi-arquitetura (ARM64) |
| `redis` | `redis:7-alpine` | — |
| `geoipupdate` | `maxmindinc/geoipupdate` fixado por digest | Ver [GEOLOCALIZACAO_MAXMIND](../03_SUSTENTACAO/GEOLOCALIZACAO_MAXMIND.md) |

---

## 3. Camadas do backend

`backend/app/` segue camadas com dependência para dentro:

| Pasta | Papel |
| :--- | :--- |
| `routers/` | Borda HTTP. NÃO DEVE importar repository. No Balcão, `backend/tests/test_balcao_arquitetura.py` barra essa importação |
| `services/` | Regra de negócio e orquestração |
| `repositories/` | Acesso a dados, sempre com filtro por `tenant_id` |
| `schemas/` | Contratos Pydantic v2 |
| `core/` | Configuração, banco, Redis, rate limit, dependências de auth/RBAC |

Módulos de domínio: geo e votação, eleitorado, candidatos, lideranças (gabinete), emendas, legislativo, tarefas, produtividade, manutenção de dados, plataforma (super-admin), tema e preferências, Balcão (`balcao*`).

---

## 4. Segurança em uma página

- **Auth:** JWT HS256 com `SECRET_KEY` obrigatória, cookie host-only, validade fixa de 1 h, sem refresh (ADR 006/026/035).
- **Rate limit:** por IP e rota (login 5 req/60 s) e por conta (10 falhas/15 min), parâmetros editáveis em `tb_configuracoes_sistema` (ADR 014).
- **IP real:** o uvicorn confia em `X-Forwarded-For` só vindo das redes internas do Docker (`FORWARDED_ALLOW_IPS`).
- **Uploads:** validação pelo conteúdo, limite de 5 MB e 40 MP, EXIF removido, acesso à foto só com sessão do gabinete dono (ADR 019).
- **Auditoria:** eventos de login, 403, exportação e exclusão; GeoIP local, sem envio de IP a terceiros; retenção de 6 meses (ADR 040).
- **Balcão:** CPF guardado com HMAC (`BALCAO_CPF_HMAC_KEY`, fail-fast se ausente); token de portal cifrado.
