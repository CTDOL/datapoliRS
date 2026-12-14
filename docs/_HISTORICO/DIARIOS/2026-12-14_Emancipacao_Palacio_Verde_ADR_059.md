---
tags: [ "diario-dev", "datapolirs", "adr-059", "palacio-verde", "emancipacao" ]
projeto: "datapolirs"
status: "Em revisão"
date: 2026-12-14
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# Diário — Emancipação do DataPoliRS do Palácio Verde (ADR global 059)

> [!tldr] Resumo Executivo
> - **Decisão:** o DataPoliRS passa a manter a documentação viva em `docs/` do próprio repositório `CTDOL/datapoliRS`. A pasta `DATAPOLIRS/` do Cofre vira histórico congelado, somente leitura.
> - **Por quê:** pedido do operador em 2026-12-14 ("no cofre CTDOL, tratar o datapoliRS como emancipado; o cofre é o palácio, somente leitura").
> - **Desvio consciente do Fluxo 024:** o modelo canônico cria um repositório `<projeto>-docs` separado. Aqui a árvore do [Modelo_Estrutura_Docs_Emancipado] foi aplicada dentro de `docs/`, como o operador pediu.

---

## 1. Evidências

| Item | Evidência | Estado |
| :--- | :--- | :---: |
| Base | `dev` @ `08008eb` (Cofre lido em `main` @ `4432672`) | ✅ |
| Árvore viva | `docs/00_INDEX.md`, `catalog-info.yaml`, `01_SISTEMA_HOJE/`, `02_ADRS/`, `03_SUSTENTACAO/`, `04_CONTRATOS_AUTO/`, `ZONAS_DE_POUSO/`, `_HISTORICO/` | ✅ |
| Arquivos antigos de `docs/` | Movidos com `git mv` para `_HISTORICO/` (nada apagado) | ✅ |
| `CLAUDE.md` do repositório | Atualizado: pouso e diário locais, Cofre só leitura | ✅ (no PR) |
| Escrita no Cofre | Nenhuma | ✅ |

---

## 2. Pendência: sinalização no Palácio Verde (Fluxo 024, Passo 3)

O Passo 3 do Fluxo 024 pede callouts no Cofre. O Cofre é somente leitura nesta operação, então o texto fica pronto aqui. Só o operador, ou uma sessão da Sala Verde do Cofre com ordem nominal, aplica.

**a) Topo de `DATAPOLIRS/00_MOC_DATAPOLIRS.md` e `DATAPOLIRS/00_CONTROLE_ENTREGA_DATAPOLIRS.md`:**

```markdown
> [!important] Emancipação para Topologia Palácio Verde + Pasta Autônoma (2026-12-14)
> O DataPoliRS foi emancipado (ADR 059). A SSoT viva é `CTDOL/datapoliRS`, pasta `docs/` (entrada: `docs/00_INDEX.md`; estado de entrega: `docs/01_SISTEMA_HOJE/ESTADO_PRODUTO.md`). Esta pasta é espelho histórico congelado. NÃO DEVE receber novas gravações.
```

**b) Frontmatter dos arquivos de `DATAPOLIRS/`:** `status: Congelado`, `congelado_em: 2026-12-14`, `congelamento: "[[00_CONGELAMENTO_ESPELHO_DATAPOLIRS_2026-12-14]]"`.

**c) Registro em `ENGENHARIA_SOFTWARE/SENTINELA_E2E/projetos_emancipados.json`:** `slug: DATAPOLIRS`, `espelho_palacio: DATAPOLIRS`, `emancipado_em: 2026-12-14`, `ssot: CTDOL/datapoliRS` (pasta `docs/`), `topologia: monorepo` (desvio do padrão `2-repos`).

**d) Termo de Congelamento** `DATAPOLIRS/00_CONGELAMENTO_ESPELHO_DATAPOLIRS_2026-12-14.md`, no modelo do Adendo 2026-12-11 da ADR 059 (baseline do Cofre `4432672`).

> [!note] `DATAPOLIRS_APEX/` e `BALCAO_INTELIGENTE_DATAPOLIRS/`
> Ficam no mesmo espelho histórico. A especificação do Balcão (DOC 012, DOC 013 e a matriz `BAL-*`) é a próxima candidata a destilar para `docs/`.
