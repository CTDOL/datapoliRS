---
tags: [ "datapolirs", "visao", "regras-de-negocio", "prd" ]
status: Ativo
versao: 1.0.0
fonte_historica: "Cofre: DATAPOLIRS/DOC_OF-datapolirs/DOC_009_PRD_DataPoliRS.md (v1.1.0) e DOC_010_TRD_DataPoliRS.md"
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Visão e Regras de Negócio Vigentes

> [!tldr] Resumo Executivo
> - **Problema:** dados eleitorais do TSE dispersos em planilhas, contatos regionais em agendas pessoais e emendas sem cruzamento com o território.
> - **Resposta:** mapa do RS com votação por município, cadastro de lideranças, emendas, tarefas e Balcão Inteligente, isolados por gabinete.
> - **Fonte:** destilado do PRD (DOC 009 v1.1.0) e do TRD (DOC 010) do Cofre, conferido contra o código em `dev` @ `08008eb`.

---

## 1. Atores e papéis

| Ator | Papel no sistema (`role`) | O que faz |
| :--- | :--- | :--- |
| Super-admin da plataforma | `super_admin` | Cria gabinetes, vê observabilidade e SOC. Não acessa dados de gabinete ([ADR 037/039](../02_ADRS/00_INDICE_ADRS.md)) |
| Administrador do gabinete | `admin` | Gerencia membros, parâmetros e exclusões |
| Operador | `operador` | Cadastra e atualiza lideranças, emendas, tarefas e atendimentos |
| Leitor | `leitor` | Só consulta mapas e tabelas |
| Cidadão (anônimo) | — | Envia demanda pelo portal público `/portal/[token]` do Balcão |

A matriz completa de permissões por papel está na ADR 036.

---

## 2. Histórias priorizadas

| Prioridade | História | Teste de aceite resumido |
| :---: | :--- | :--- |
| **P1** | Mapa eleitoral municipal | Clicar num município abre a ficha com votação histórica; filtro por ano e cargo recalcula o mapa coroplético |
| **P2** | Lideranças regionais | Liderança ligada a vários municípios (N:N), com foto e contato, visível na lista e no mapa |
| **P3** | Emendas orçamentárias | Filtrar por função de governo e ver empenhado, liquidado e pago por município |
| **P4** | Balcão Inteligente (ONDA 2) | Demanda entra pelo portal em quarentena, passa por triagem e vira atendimento com protocolo `BAL-AAAA-XXXXXX` |

---

## 3. Requisitos funcionais

| ID | O sistema DEVE… | Hist. |
| :--- | :--- | :---: |
| FR-001 | Renderizar a malha dos 497 municípios do RS com camadas coropléticas | P1 |
| FR-002 | Consultar votação por município, zona e seção, por pleito parametrizado (ADR 013) | P1 |
| FR-003 | Isolar dados de gabinetes por `tenant_id` obrigatório em toda tabela transacional | P1 |
| FR-004 | Autenticar por cookie HttpOnly same-origin com JWT de validade fixa de 1 h, sem refresh (ADR 035) | P1 |
| FR-005 | Cadastrar, editar, inativar e buscar lideranças ligadas a um ou mais municípios | P2 |
| FR-006 | Aceitar upload de foto validando pelo conteúdo, removendo EXIF e gravando com nome por hash | P2 |
| FR-007 | Rastrear emendas federais e estaduais com totais por município e fase de pagamento | P3 |
| FR-008 | Oferecer interface mobile-first com gaveta off-canvas sem cobrir o mapa (ADR 027) | P1 |
| FR-009 | Oferecer busca textual global | P1 |
| FR-010 | Exibir selo de ambiente (DEV / HML / PROTÓTIPO) no topo (ADR 025) | P1 |
| FR-011 | Disponibilizar portal público por token, com rate limit, que grava demandas como `PENDENTE` | P4 |
| FR-012 | Extrair telefone, e-mail, CPF e município por regra determinística e detectar duplicidade (SHA-256 + similaridade) | P4 |
| FR-013 | Usar IA só para preencher campos vazios na triagem, sem sobrescrever valor extraído | P4 |
| FR-014 | Manter atendidos e linha do tempo em regime append-only | P4 |
| FR-015 | Exigir despacho e evidência para resolver demanda e alertar assunto semelhante em 365 dias | P4 |
| FR-016 | Mostrar grafo de correlações entre atendidos, demandas, municípios e tags do mesmo `tenant_id` | P4 |

---

## 4. Regras inegociáveis (TRD)

1. **Isolamento de tenant:** o `tenant_id` vem do JWT no servidor, nunca do cliente. O filtro é aplicado nos repositories e services. O banco não tem RLS (dívida M6, ver [ESTADO_PRODUTO](ESTADO_PRODUTO.md)).
2. **Banco evolutivo:** toda mudança de schema é migração Alembic versionada. Mudança destrutiva segue Expand → Transition → Contract. Nada de DDL manual em produção.
3. **Sessão host-only:** cookie `HttpOnly; SameSite=Lax; Secure` sem atributo `Domain`. O navegador fala só com a própria origem; o Next.js repassa `/api/*` para a API (ADR 026).
4. **Confinamento Docker:** em DEV/HML todo bind de porta usa `127.0.0.1`. Em produção nenhum serviço publica porta no host.
5. **Deploy com humano:** produção só sobe por `workflow_dispatch` na `main`, com aprovação do revisor no environment `producao` (ADR 031/034/043).

---

## 5. Fora de escopo (v1)

- Disparo em massa de mensagens.
- App nativo de loja (o sistema é web responsivo).
- IA generativa autônoma para redigir textos.
- Votação ou enquete aberta ao público.

---

## 6. Critérios de sucesso

| ID | Meta |
| :--- | :--- |
| SC-001 | Malha dos 497 municípios carregada em menos de 1,5 s em 4G |
| SC-002 | CI 100% verde (`test-backend`, `test-frontend`; `e2e` e `ensaio-deploy` em PR para `main`) |
| SC-003 | Zero vazamento entre gabinetes nos testes negativos (`backend/tests/test_isolamento_tenant.py`) |
| SC-004 | Disponibilidade de 99,5% em produção |
| SC-005 | Cenários `BAL-*` do Balcão verdes em pytest, Vitest e Playwright, sem acoplamento direto às tabelas de tarefas |
