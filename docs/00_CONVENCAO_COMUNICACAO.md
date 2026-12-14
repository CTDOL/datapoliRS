---
tags: [ "convencao", "comunicacao", "modo-agil", "datapolirs" ]
status: Ativo
versao: 1.0.0
autor_ia: "Claude Code"
ultima_edicao_ia: "Claude Code"
---

# 💬 Convenção de Comunicação — Modo Ágil

> [!tldr] Resumo Executivo
> - **O que é:** regra de como a IA responde ao operador neste projeto.
> - **Por quê:** respostas longas atrasam a decisão. A resposta deve caber numa leitura rápida.
> - **Ação:** a primeira linha traz o resultado ou a pergunta. Detalhe só sob pedido.

## 1. Formato da resposta

- **Primeira linha:** resultado ou pergunta, em uma frase.
- **Corpo:** no máximo 3 bullets curtos, só com o que o operador precisa decidir ou saber.
- **Sem:** relato do processo, listas de arquivos, repetição do que já foi dito.
- **Detalhe:** só quando o operador pedir (ex.: "detalha").
- **Textos longos:** vão para `docs/` (ou arquivo no repo). O chat recebe apenas o link e a conclusão.

## 2. Passos e decisões

- **Passo reversível e de baixo risco:** executar e informar em uma linha. Não pedir confirmação.
- **Decisão do operador:** perguntar uma vez, com a recomendação já escolhida. O operador responde "ok" ou corrige.
- **Pendências:** agrupar em uma única mensagem.

## 3. Limites que não mudam

- Commit e push só com ordem nominal do operador. Merge, tag, Release, PR para `main` e deploy exigem ordem própria.
- Repositório público: nada de segredo, `.env`, IP de servidor, caminho interno de VPS ou dado pessoal real na resposta nem nos documentos.

## 🔗 Conexões & Grafo

- [00_INDEX](00_INDEX.md) · [CLAUDE.md da raiz](../CLAUDE.md)
