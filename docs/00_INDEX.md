---
tags: [ "indice", "datapolirs", "adr-059", "sala-verde" ]
status: Ativo
versao: 1.0.0
emancipado_em: 2026-12-14
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# 🟢 DataPoliRS — Porta de Entrada da Documentação

> [!tldr] Resumo Executivo
> - **O que é:** plataforma de inteligência territorial e eleitoral do Rio Grande do Sul, com área de gestão por gabinete (multi-tenant) e Balcão Inteligente de atendimento.
> - **Onde está a verdade:** esta pasta `docs/` é a **SSoT viva** do projeto desde 2026-12-14. A pasta `DATAPOLIRS/` do Cofre CTDOL (Palácio Verde) virou **histórico congelado, somente leitura**.
> - **Como ler:** siga o Teste dos 30 Minutos abaixo.

---

## 1. Ficha do sistema

| Campo | Valor |
| :--- | :--- |
| **Versão em produção** | `v0.2.2` (Release de 2026-10-25, `main` @ `39df1ef`) |
| **Candidata** | `v0.3.0` (ONDA 2, Balcão Inteligente), `dev` @ `08008eb`, CI verde em 2026-11-14 |
| **Produção** | `https://datapoli.ctdol.com.br` · API `https://api-datapoli.ctdol.com.br/health` |
| **Esteira** | `dev` → `hml` (espelho local) → PR para `main` → deploy manual por `workflow_dispatch` ([ADR 043](02_ADRS/00_INDICE_ADRS.md)) |
| **Stack** | FastAPI (Python 3.11) · Next.js 16 + React 19 · PostgreSQL 16 + PostGIS · Redis 7 · Alembic · worker ETL · Docker |
| **Regime** | Protótipo (Regra 7.4.1 do Cofre), vigente até 2027-01-22. Só gabinete de teste, sem dado real |

---

## 2. Teste dos 30 minutos

| Pergunta | Onde responder |
| :--- | :--- |
| O que o sistema faz e como se conecta? | [VISAO_E_REGRAS](01_SISTEMA_HOJE/VISAO_E_REGRAS.md) + [ARQUITETURA_C4](01_SISTEMA_HOJE/ARQUITETURA_C4.md) |
| Em que pé está a entrega? | [ESTADO_PRODUTO](01_SISTEMA_HOJE/ESTADO_PRODUTO.md) |
| Por que foi construído assim? | [Índice de ADRs](02_ADRS/00_INDICE_ADRS.md) |
| Como rodo local, faço deploy e recupero? | [AMBIENTE_LOCAL](03_SUSTENTACAO/AMBIENTE_LOCAL.md) · [RUNBOOK_DEPLOY](03_SUSTENTACAO/RUNBOOK_DEPLOY.md) · [TROUBLESHOOTING](03_SUSTENTACAO/TROUBLESHOOTING.md) |
| Qual o contrato técnico vigente? | [04_CONTRATOS_AUTO](04_CONTRATOS_AUTO/README.md) (gerado do código) |
| Qual o plano de entrega do Balcão (requisitos, pendências, MVP)? | [PREVOO_BALCAO_MVP](03_PLANOS/PREVOO_BALCAO_MVP.md) |
| Como foi o encerramento de hoje e o que só o Jonas faz? | [Handover de encerramento](ZONAS_DE_POUSO/OUTPUTs_CLAUDE/2026-12-14_Relatorio_Handover_DATAPOLIRS_Encerramento_Sessao.md) |
| Qual o laudo de segurança (N4) do portal e do isolamento do Balcão? | [LAUDO_N4_BALCAO_V0.3.0](03_PLANOS/LAUDO_N4_BALCAO_V0.3.0.md) |
| Como a IA deve responder neste projeto? | [Convenção de Comunicação (modo ágil)](00_CONVENCAO_COMUNICACAO.md) |

---

## 3. Mapa da pasta

```text
docs/
├── 00_INDEX.md            # esta página
├── 00_CONVENCAO_COMUNICACAO.md  # regra de resposta da IA (modo ágil)
├── catalog-info.yaml      # metadados de catálogo (Backstage)
├── 01_SISTEMA_HOJE/       # estado vivo: visão, arquitetura, estado do produto
├── 02_ADRS/               # decisões (append-only); índice das ADR 001–048 e novas ADRs
├── 03_PLANOS/             # planos de entrega (pré-voo do Balcão)
├── 03_SUSTENTACAO/        # ambiente local, deploy, troubleshooting, GeoIP
├── 04_CONTRATOS_AUTO/     # contratos gerados do código (OpenAPI, schema)
├── ZONAS_DE_POUSO/        # handovers de sessões de IA aguardando promoção
└── _HISTORICO/            # arquivo morto: relatórios antigos, MVP legado, diários
```

---

## 4. Relação com o Cofre CTDOL (Palácio Verde)

- O Cofre é **somente leitura** para este projeto. Ele continua fonte de normas globais (Constituição `AGENTS.md`, Fluxos, Modelos, BIBLION, ADRs globais 035/036/059).
- A documentação de produto que vivia em `COFRE_CTDOL_2026/DATAPOLIRS/` (MOC, Controle de Entrega, DOC 001–013, ADR 001–048, Diários 001–024) é **histórico**. Consulte para contexto. Não edite.
- Toda escrita nova do projeto (estado, ADR, handover, diário) acontece **aqui**.
- Detalhes da emancipação: [Diário de emancipação](_HISTORICO/DIARIOS/2026-12-14_Emancipacao_Palacio_Verde_ADR_059.md).

## 5. Zonas de Pouso

- Handovers de sessões de IA pousam em `ZONAS_DE_POUSO/OUTPUTs_<MOTOR>/` com o nome `AAAA-MM-DD_Relatorio_Handover_DATAPOLIRS_<Tema>.md`.
- Ao promover, a IA DEVE atualizar `01_SISTEMA_HOJE/` e `03_SUSTENTACAO/` e mover o handover para `_HISTORICO/HANDOVERS/AAAA-MM/`.
- Handover NÃO DEVE ir para o Cofre.

> [!warning] Repositório público
> `CTDOL/datapoliRS` é público. Esta pasta NÃO DEVE conter segredo, IP de servidor, caminho interno da VPS, dado pessoal real nem termo vedado pela Regra 18 do Cofre. Detalhe operacional sensível fica no Cofre (somente leitura) ou com o operador.
