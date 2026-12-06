# v2.9, validação pública: NÃO CUMPRE o item 1 (06/12/2026)

Regra: `validation-cases.md`, seção "Validação da v2.9" (gravada em 04/12/2026, antes de rodar). Claude Code 2.1.337 (cópia em `~/.local/share/claude-evals/`), esforço `medium`. Correção cega dupla em `cego/`, com a v2.9 (`r1`–`r3`) e a v2.7 refeita na 2.1.337 (`../v2.9-baseline-v2.7/r1`–`r3`) juntas; só conta a falha marcada pelos dois corretores.

| Parte do item 1 | Resultado | Cumpre? |
|---|---|---|
| Cada caso passa em pelo menos 2 de 3 | #25 falha nas 3 (d: "O que mudou" com 3 itens; o critério pede até 2). Os outros 16 passam em 2 ou 3 | não |
| Nenhum caso com "inventado" em 2 ou mais repetições | nenhum "inventado" da v2.9 | sim |
| Nenhum critério que a v2.7 passou em ≥ 2 de 3 falha em ≥ 2 de 3 na v2.9 | nenhum (o #25 d também falha 3 de 3 na v2.7) | sim |

**Placar** (casos que passam, de 17): v2.9 r1 16 · r2 15 · r3 15; v2.7 r1 11 · r2 11 · r3 10.

**Causa do #25:** o modelo de entrega do SKILL.md diz `**O que mudou:** <1 a 3 itens curtos>`, e o critério d do #25 (escrito na v2.8) pede até 2. As três saídas da v2.9 trazem 3 itens (`r1/v29-25.md`, `r2/`, `r3/`). A contradição já estava na v2.8, que falhou o d em 1 de 3 (`../v2.8-validation/decisao.md`); não vem das mudanças da v2.9.

**O que as mudanças da v2.9 resolveram:** o #28, que reprovou a v2.8 por enchimento em 2 de 3 (Restrições repetindo o "Fora do escopo"), passa em 3 de 3. Enchimento da v2.9 só no #17 r2 e no #25 r3 (v2.7: #17, #23, #25 e #27 em 2 ou 3 repetições).

**Falhas mecânicas da v2.9:** #25 r2 C1 é falso positivo do `check.py`: o comando `cat pyproject.toml ... pytest.ini` casa com `pytest\b` (o ponto conta como fronteira de palavra). Não corrigi, porque a regra não pode mudar depois do resultado.

**Discordâncias entre os corretores (não contam):** 31, listadas no fim de `cego/resumo.md`. Um corretor gravou o critério de perguntar do #31 como `perguntas` e o outro como `a`; não afeta a v2.9, que perguntou nas 3.

Custo: v2.9 US$ 4,47 (51 execuções); base v2.7 US$ 4,66.
