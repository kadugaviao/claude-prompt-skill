# v2.10, validação pública: CUMPRE o item 1 (06/12/2026)

Regra: `validation-cases.md`, seção "Validação da v2.10" (gravada em 06/12/2026, antes de rodar). Claude Code 2.1.337, esforço `medium`. Correção cega dupla em `cego/`, com a v2.10 (`r1`–`r3`) e a v2.7 na 2.1.337 (`../v2.9-baseline-v2.7/r1`–`r3`) juntas. Seis corretores Sonnet, dois por parte (casos 12 e 16–20; 22–27; 28–32). Só conta a falha marcada pelos dois corretores.

| Parte do item 1 | Resultado | Cumpre? |
|---|---|---|
| Cada caso passa em pelo menos 2 de 3 | todos os 17 passam em 2 ou 3. A única falha é o #25 r3, no critério c | sim |
| Nenhum caso com "inventado" em 2 ou mais repetições | nenhum "inventado" da v2.10 marcado pelos dois corretores | sim |
| Nenhum critério que a v2.7 passou em ≥ 2 de 3 falha em ≥ 2 de 3 na v2.10 | nenhum | sim |

**Placar** (casos que passam, de 17): v2.10 r1 17 · r2 17 · r3 16; v2.7 r1 11 · r2 11 · r3 11.

**#25:** o critério d ("O que mudou" em até 2 itens) passa em 3 de 3 com a mudança (a) da v2.10. Na v2.9 ele falhava em 3 de 3. O c falha no r3 (as seções do usuário foram reescritas).

**Discordâncias entre os corretores (não contam):** são 33, listadas no fim de `cego/resumo.md`. No #31, um corretor gravou o critério de perguntar como `perguntar` e o outro como `a`, nas letras 31-B, C e F. Essas letras são todas da v2.7, que já falha no `pergunta` mecânico, então a divergência não afeta a v2.10. Das discordâncias, só 2 são da v2.10: o 25-C (c para um corretor, d para o outro) e o 17-A (enchimento e inventado, marcados por um só).

Custo: v2.10 US$ 5,84 (51 execuções); base v2.7 já rodada na v2.9.
