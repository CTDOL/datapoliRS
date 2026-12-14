# Âncora de Governança — DATAPOLIRS (projeto emancipado, ADR global 059)

> [!tldr] Diretriz do Claude Code
> - **Projeto:** DATAPOLIRS, emancipado do Cofre em 2026-12-14.
> - **SSoT viva:** `docs/` deste repositório. Comece por `docs/00_INDEX.md`.
> - **Palácio Verde (Cofre CTDOL):** `/Users/cpinfo/Documents/COFRE_CTDOL_2026`, **somente leitura**.
> - **Zona de Pouso:** `docs/ZONAS_DE_POUSO/OUTPUTs_CLAUDE/`.
> - **Assinatura:** `🟣 Claude Code`.

## 1. Fonte da verdade e Palácio Verde
1. A documentação viva do projeto (estado de entrega, arquitetura, ADRs, sustentação) mora em `docs/`. Divergência entre `docs/` e o Cofre resolve-se a favor de `docs/`.
2. O Cofre PODE e DEVE ser lido para normas globais: `.agents/AGENTS.md`, Fluxos, Modelos, BIBLION, skills e ADRs globais (ex.: 035/036 Docker, 059 Palácio Verde).
3. A pasta `DATAPOLIRS/` do Cofre é histórico congelado. A IA PODE consultá-la para contexto. A IA NÃO DEVE tratá-la como estado atual.
4. A IA NÃO DEVE criar, alterar ou apagar arquivo no Cofre, nem rodar `git add`, `commit` ou `push` nele. Isso vale também para handover, diário e Fechamento Diário. Única exceção: ordem nominal expressa do operador na sessão.
5. O acesso local ao Cofre está em `permissions.additionalDirectories` do `.claude/settings.json` (não versionado). A configuração libera escrita; o regime somente leitura depende desta regra.

## 1.1 Comunicação (modo ágil)
- Primeira linha = resultado ou pergunta, em uma frase. Até 3 bullets curtos, só o que o operador precisa decidir ou saber.
- Sem relato do processo nem listas de arquivos. Detalhe só sob pedido.
- Passo reversível e de baixo risco: fazer e informar em uma linha. Pergunta só para decisão do operador, com a recomendação já escolhida, agrupada em uma mensagem.
- Texto longo vai para `docs/`; o chat recebe o link. Regra completa: `docs/00_CONVENCAO_COMUNICACAO.md`.

## 2. Soberania Git (Regra 7.5)
- A IA NÃO DEVE rodar `git commit` ou `git push` sem ordem nominal do operador na sessão. Um pedido que inclui commit e push vale como ordem para aquele pedido.
- Merge, tag, Release e PR para `main` exigem ordem própria.
- Fluxo de branches (ADR 043): trabalho entra por PR em `dev`; `dev` → `hml` (espelho local) → PR `hml` → `main`.
- Mensagem de commit: `tipo(escopo): mensagem [Claude Code]`, `Refs #NN` (nunca `Closes #NN`) e `Co-authored-by: Claude Code <claude@anthropic.com>`.
- **Repositório público:** NÃO DEVE entrar em commit segredo, `.env`, IP de servidor, caminho interno da VPS ou dado pessoal real.

## 3. Governança Docker e confinamento local (ADR global 035/036)
- **Localhost only:** binds de porta só em `127.0.0.1`. Bind em `0.0.0.0` no host é proibido.
- **Boot:** `restart: "no"` no compose de desenvolvimento.
- **Volumes nomeados** para dependências (`node_modules`, `.next`) e dados (Postgres, Redis).

## 4. Banco evolutivo (Regra 12.2)
- Toda mudança de schema ou dado é migração Alembic versionada. DDL/DML manual em produção é proibido.
- Desenvolver e testar contra banco local isolado em Docker.
- Mudança destrutiva em produção segue Expand → Transition → Contract.
- O CI aplica a cadeia completa de migrações do zero em contêiner efêmero.

## 5. Deploy (Regra 7.4)
- Produção sobe só por `workflow_dispatch` do workflow **Deploy Produção**, com ordem nominal do operador. Runbook: `docs/03_SUSTENTACAO/RUNBOOK_DEPLOY.md`.
- A IA NÃO DEVE abrir SSH na VPS.

## 6. Consulta à BIBLIOTECA (RAG local do Cofre, leitura)
```bash
python3 "/Users/cpinfo/Documents/COFRE_CTDOL_2026/.agents/skills/rag_local/scripts/rag_engine.py" search "<dúvida>" --top-k 3
```

## 7. Handover e registro de etapas
- Ao fechar sessão de desenvolvimento, diagnóstico ou refatoração, a IA DEVE gravar o relatório (padrão SLC) em `docs/ZONAS_DE_POUSO/OUTPUTs_CLAUDE/AAAA-MM-DD_Relatorio_Handover_DATAPOLIRS_<Tema>.md`.
- Ao promover um handover, a IA DEVE atualizar `docs/01_SISTEMA_HOJE/` e `docs/03_SUSTENTACAO/` e mover o arquivo para `docs/_HISTORICO/HANDOVERS/AAAA-MM/`.
- **Registro de etapas (4.3):** cada etapa de um plano de adequação fecha com `Adequação · Etapa N — <o que mudou> (<dev | hml | produção>)`, gravada em `docs/01_SISTEMA_HOJE/ESTADO_PRODUTO.md` e no diário da sessão em `docs/_HISTORICO/DIARIOS/`.
- **Decisão nova:** ADR nova em `docs/02_ADRS/`, a partir da 049. ADR antiga não é reescrita; recebe aviso `[!warning]` datado (8.1).
- **Drift (4.4):** afirmar divergência só com arquivo e linha conferidos. ADR por número: conferir `docs/02_ADRS/` e, para ADR global, `REINO_MENTAL/04_LIVRO_CONSOLIDADO/04-1ADRs_CTDOL/` no Cofre.
- **Prova de mutação (12.4):** teste negativo novo só vale depois de visto falhando com a proteção quebrada de propósito. Restaurar com `git checkout -- <arquivo>` e conferir com `git diff --quiet`. Rate limiter e afins são neutralizados só no módulo de teste (ex.: `backend/tests/test_isolamento_tenant.py`).
- **Aprendizado global:** quando valer para outros projetos, a IA PODE propor ao operador. Só a Sala Verde do Cofre, com ordem nominal, leva ao Palácio.
