# v2.11, validação pública: NÃO CUMPRE o item 1 (08/12/2026)

Regra: `validation-cases.md`, seção "Validação da v2.11" (gravada em 06/12/2026, antes de rodar). Claude Code 2.1.337, esforço `medium`. A correção cega dupla está em `cego/`, com a v2.11 (`r1`–`r3`) e a v2.7 (`../v2.9-baseline-v2.7/r1`–`r3`) juntas. Seis corretores Sonnet, dois por parte (casos 12 e 16–20; 22–27; 28–32). Só conta a falha marcada pelos dois corretores. Os seis gravaram o julgamento completo antes de o limite de uso interromper a sessão. Conferi que cada letra tem todas as marcas.

| Parte do item 1 | Resultado | Cumpre? |
|---|---|---|
| Cada caso passa em pelo menos 2 de 3 | O **#23 passa só no r1**: no r2 falha em inventado e no r3 em enchimento. Os outros 16 passam em 2 ou 3 | não |
| Nenhum caso com "inventado" em 2 ou mais repetições | o #23 tem inventado só no r2 (1 de 3) | sim |
| Nenhum critério que a v2.7 passou em 3 de 3 falha em ≥ 2 de 3 na v2.11 (D39) | nenhum critério da v2.11 falha em 2 ou mais repetições | sim |

**Placar** (casos que passam, de 17): v2.11 r1 17 · r2 14 · r3 14; v2.7 r1 10 · r2 11 · r3 11.

**#23** ("renomeia a função calcula_frete pra calcular_frete no projeto todo"):
- r2, inventado: "apesar de o pacote ter versão publicada (0.3.0)". O `pyproject.toml` tem a versão 0.3.0, mas nada no projeto diz que ela foi publicada. Na v2.10, um corretor só marcou a mesma frase (23-B).
- r3, enchimento: frases removíveis, entre elas "O log fica como está." e "Também fica de fora qualquer outra mudança de nome ou de comportamento."

Sozinhas, nenhuma das duas falhas reprovaria o caso. Juntas, deixam o #23 passando em só 1 de 3.

**O que as mudanças da v2.11 mantiveram:** o #25, o #26, o #31 e o #32 passam 3 de 3, como na v2.10. A v2.7 falha nos quatro, em todas as repetições.

**Falhas isoladas da v2.11 (1 de 3):** #12 enchimento (r3), #16 f (r2), #18 e (r3), #22 enchimento (r2).

**Discordâncias entre os corretores (não contam):** 20, listadas no fim de `cego/resumo.md`. Com os critérios nomeados pela letra da régua, o critério de perguntar do #31 ficou com a mesma chave (`a`) nas duas correções.

Custo: v2.11 US$ 4,67 (51 execuções). A base v2.7 já tinha sido rodada na v2.9.
