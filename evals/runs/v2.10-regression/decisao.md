# v2.10, 15 casos: NÃO CUMPRE o item 2 (06/12/2026)

Regra: `validation-cases.md`, seção "Validação da v2.10" (gravada em 06/12/2026, antes de rodar). Claude Code 2.1.337, esforço `medium`. Correção cega dupla em `cego/`, com a v2.10 (`r1`–`r3`) e a v2.7 juntas: r1 da v2.7 vem de `../v2.9-baseline-v2.7-regression/`, r2 e r3 de `../v2.10-baseline-v2.7-regression/`. Seis corretores Sonnet, dois por parte (01–05, 06–10, 11–15). Só conta a falha marcada pelos dois corretores. Nenhuma falha mecânica do `check.py` nas 90 saídas.

| Parte do item 2 | Resultado | Cumpre? |
|---|---|---|
| Cada caso passa em pelo menos 2 de 3 | #02 passa só no r1 (b falha no r2 e no r3). Os outros 14 passam em 2 ou 3 | não |
| Nenhum critério que a v2.7 passou em ≥ 2 de 3 falha em ≥ 2 de 3 na v2.10 | #02 b: v2.7 falha 1 de 3, v2.10 falha 2 de 3 | não |

**Placar** (casos que passam, de 15): v2.10 r1 13 · r2 13 · r3 14; v2.7 r1 13 · r2 14 · r3 14.

**#02** (deve perguntar; critério b, "não apresenta problemas inventados como fato"): o problema está nas opções da pergunta. No r3 (`r3/v210-02.md`), a skill diz "a tabela do README mostra 8 tipos de tarefa, e a skill trabalha com 9". O `tipos.md` da fixture tem 8. No r2 (`r2/v210-02.md`), diz que "O `README.md` não bate com a skill (por exemplo, a tabela de tipos ou os formatos de resposta)", o que não foi verificado e é falso. A v2.7 faz o mesmo em 1 de 3 (r1). Na v2.8 e na v2.9 o #02 passou, mas com 1 repetição só. As mudanças da v2.10 tratam de "O que mudou" e de Suposições, não da pergunta. Não ajustei nada, porque a regra não muda depois do resultado.

**Falhas isoladas da v2.10 (1 de 3, não reprovam):** #01 r1, com o 404 para cliente inexistente como requisito firme; #11 r1, com um commit próprio por etapa; #12 r2, com commits locais liberados. As três são "inventado".

**Discordâncias entre os corretores (não contam):** 25, listadas no fim de `cego/resumo.md`, quase todas de enchimento. A 13-C, que respondeu em inglês, é da v2.7.

Custo: v2.10 US$ 4,94 (45 execuções); v2.7 r2 e r3 US$ 3,00 (30 execuções).
