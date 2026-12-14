---
tags: [ "datapolirs", "adr", "indice" ]
status: Ativo
versao: 1.0.0
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Índice de ADRs do DataPoliRS

> [!tldr] Resumo Executivo
> - As **ADR 001 a 048** nasceram no Cofre CTDOL e ficam lá como histórico congelado, somente leitura: `COFRE_CTDOL_2026/DATAPOLIRS/DOC_OF-datapolirs/ADR_NNN_datapolirs_*.md`.
> - O texto integral NÃO foi copiado para cá porque o repositório é público e várias ADRs trazem detalhe operacional da VPS.
> - **Toda ADR nova nasce nesta pasta**, a partir da **ADR 049**, no formato `ADR_NNN_datapolirs_<Titulo_Curto>.md`.

---

## 1. Regras desta pasta (append-only)

1. Uma decisão nova DEVE gerar uma ADR nova. Uma ADR antiga NÃO DEVE ser reescrita.
2. Quando uma decisão mudar, a ADR nova DEVE dizer quem ela substitui. A antiga recebe aviso `> [!warning]` datado e `status: Substituído` (Regra 8.1 do Cofre). Para as ADR 001–048, o aviso fica registrado na tabela abaixo, porque o Cofre é somente leitura.
3. A ADR DEVE ter frontmatter com `status`, `date`, `autor_ia` e `ultima_edicao_ia`.
4. As ADRs globais do Cofre (ex.: 035/036 Docker, 059 Palácio Verde) continuam valendo e são citadas como "ADR global NNN".

---

## 2. ADRs herdadas do Cofre (001–048)

| Nº | Decisão | Status | Data |
| :---: | :--- | :--- | :--- |
| 001 | Plano de Arquitetura e Desenvolvimento: datapoliRS | Proposto | 2026-08-18 |
| 002 | Arquitetura de Autenticação e Isolamento Multi-Tenant | Aceito | 2026-08-18 |
| 003 | Fundação Frontend e Padrão Mono-repo | Aceito | 2026-08-18 |
| 004 | Homologação QA e Isolamento via Docker | Aceito | 2026-08-18 |
| 005 | Refatoração de Segurança e Performance do Frontend (Zero Trust & Edge) | Aceito | 2026-08-20 |
| 006 | Transporte de JWT via Cookie HttpOnly e Proteção XSS | Aceito | 2026-08-22 |
| 007 | Adoção de DOM Markers no MapLibre GL e Registro de Débito Técnico | Substituído | 2026-08-22 |
| 008 | Adoção de Alembic, Tabela Central de Tenants e RBAC | Aceito | 2026-08-22 |
| 009 | Unificação da Stack de Mapas no Frontend com Leaflet (3 Modos) | Aceito | 2026-08-22 |
| 010 | Módulos de Emendas Orçamentárias e Monitoramento Legislativo Multi-Fonte | Aceito | 2026-08-23 |
| 011 | Blindagem da Esteira CI/CD com Migrations Alembic Reais e Quality Gates Frontend | Aceito | 2026-08-23 |
| 012 | Módulo de Configurações do Gabinete, Gestão de Membros e Exportação de Dados | Aceito | 2026-08-23 |
| 013 | Parametrização Dinâmica de Pleitos Eleitorais e Suporte Multi-Cargo/Multi-Ano | Aceito | 2026-08-23 |
| 014 | Configurações Dinâmicas de Sistema em Runtime com Cache Redis e Rate Limiting Editável | Aceito | 2026-08-23 |
| 015 | Blindagem Docker Zero-Trust, Poda do Repositório Git e Eleição da VPS OCI para Deploy | Aceito | 2026-09-11 |
| 016 | Refatoração para Monorepo Canônico, Segregação Backend/Frontend e Higienização Sanitária | Aceito | 2026-09-11 |
| 017 | Migração de Basemap para Esri Canvas Dual-Layer, Invalidação Automática de Cache GeoJSON e Parametrização do ETL | Aceito | 2026-09-11 |
| 018 | Adoção de Reverse Proxy Nginx para Produção e Segregação por Subdomínios (App vs API) | Aceito | 2026-09-12 |
| 019 | Modelagem N:N de Lideranças por Municípios, Upload Seguro de Mídia e Preservação de Rótulos do TSE | Aceito | 2026-09-12 |
| 020 | Blindagem Full-Stack do CI/CD com Playwright E2E e Erradicação do Antipadrão Loopback Localhost | Aceito | 2026-09-12 |
| 021 | Adoção de Matriz de Componentes shadcn/ui sob Tailwind v4 e Contorno do Bug de Resolução no Turbopack | Aceito | 2026-09-12 |
| 022 | Esteira de CI/CD com Paridade de Produção e Deploy Pull-Based na VPS Oracle (Piloto) | Substituído | 2026-09-12 |
| 023 | Comissionamento Arquitetural e Setup Inicial do Projeto datapoliRS | Aceito | 2026-08-18 |
| 024 | Implementação da Esteira de CI/CD (ADR_022) e Correção do Mecanismo de Cookie Cross-Subdomínio | Aceito | 2026-09-12 |
| 025 | Selo Visual de Ambiente (Desenvolvimento/Homologação) na Interface | Aceito | 2026-09-13 |
| 026 | Cookie de Sessão *Host-Only* via Reescrita Same-Origin | Aceito | 2026-09-13 |
| 027 | Responsividade Mobile, Drawer Off-Canvas e Z-Index Stacking sobre Leaflet | Aceito | 2026-09-15 |
| 028 | Endurecimento da Esteira CI/CD, Gate de Paridade com Certificado Efêmero e Branch Protection | Aceito | 2026-09-15 |
| 029 | Cache HTTP para GeoJSON com Stale-While-Revalidate e Alerta Estrutural de Backups | Aceito | 2026-09-15 |
| 030 | Busca Legislativa — Curinga na ALRS, Orçamento de Timeout sob o Proxy do Next e Contrato `fontes_com_erro` | Aceito | 2026-09-16 |
| 031 | Gate Humano de Deploy — Required Reviewer no Environment `producao` | Aceito | 2026-09-16 |
| 032 | Ressincronização Manual da Situação do Projeto de Lei com a Fonte Oficial | Aceito | 2026-09-16 |
| 033 | Página de Manutenção, Fila de Cargas e Ativação Auditada de Dados Eleitorais | Aceito | 2026-10-22 |
| 034 | Pipeline Unificado de CI/CD, Deploy ARM64 na OCI via Workflow Dispatch e Carga Inicial | Aceito | 2026-10-22 |
| 035 | Sessão por JWT de Validade Fixa (1 h) sem Refresh Token | Aceito | 2026-10-22 |
| 036 | Matriz de Permissões por Papel (RBAC) para o Gabinete | Aceito | 2026-10-23 |
| 037 | Papel de Super-Admin da Plataforma (criação de gabinetes) | Aceito | 2026-10-23 |
| 038 | Tema de Cores por Gabinete (paleta do partido) | Aceito | 2026-10-23 |
| 039 | Área da Plataforma Separada da Área do Gabinete | Aceito | 2026-10-23 |
| 040 | Observabilidade, Logs de Acesso, Expurgo e Painel SOC | Aceito | 2026-10-23 |
| 041 | Personalização do Sistema pela Identidade do Gabinete (tema claro ou escuro e cor em todo o sistema) | Aceito | 2026-10-24 |
| 042 | Preferências Pessoais Persistidas no Servidor | Aceito | 2026-10-24 |
| 043 | Esteira em Dois Fluxos — Espelho HML Local e Produção por Release SemVer | Aceito | 2026-10-24 |
| 044 | Avaliação do n8n para Orquestração e Automação do DATAPOLIRS | Proposto | 2026-10-24 |
| 045 | Envio de E-mail Transacional via Resend com Chave Dedicada ao DATAPOLIRS | Proposto | 2026-10-24 |
| 046 | Tarefas com Múltiplos Responsáveis, Prazos, Origem Livre e Visão de Calendário | Aceito | 2026-10-24 |
| 047 | Ensaio de Deploy com Volumes Novos, Permissão em Volumes Nomeados e Blindagem de Scripts Remotos | Aceito | 2026-10-25 |
| 048 | Adoção Modular do Balcão Inteligente de Atendimento Fora do APEX (`FastAPI + PostgreSQL + Next.js`) | Aceito | 2026-11-13 |

### Observações de vigência (registradas aqui, Cofre somente leitura)

- **007** foi substituída pela **009** (Leaflet em vez de MapLibre).
- **022** foi substituída pela **034** (pipeline único com `workflow_dispatch`).
- **018** está superada em parte: desde 2026-10-20 a borda pública é o gateway Nginx da infraestrutura da VPS, fora deste repositório. O template em `nginx/templates/` é só referência.
- **024**, na parte do cookie entre subdomínios, foi revista pela **026** (cookie host-only).
- **044** e **045** seguem `Proposto` e não têm implementação ativa em produção.

---

## 3. ADRs nascidas no repositório (049 em diante)

| Nº | Decisão | Status | Data |
| :---: | :--- | :--- | :--- |
| — | Nenhuma ainda | — | — |
