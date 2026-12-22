# v2.13 iteração 1: decisão (22/12/2026)

Régua gravada antes de rodar em validation-cases.md ("v2.13, iteração 1").

## D44 conjunta (13 públicos + 10 sintéticos; v2.13 × 2 contra v2.12)
- a: empata, +0,10 ± 0,10 por caso (23 casos); saídas que passam: v2.13 37/46 · v2.12 42/59
- b: NÃO, inventado em 7% das saídas da v2.13 (17-A, 46-B, 50-B) contra 3% da v2.12
- c: NÃO, o #57 traz a faixa de horas e a contagem de linhas do log como fato (v2.13 2/2, v2.12 0/2)
- d: sim, o #60 pergunta nas duas
- âncoras 9/12 (referência 9)

Melhorou: enchimento (#17 3/3 → 0/2, #44 3/3 → 0/2, #56 2/2 → 0/2), #54 classificado como comparação, com fontes (2/2 → 0/2), #59 verifica por etapa em 1 de 2, #44 sem inventado.
Piorou: #57 (c), #27 (prompt em português para um pedido em inglês, 2/2 contra 0/3), 3 inventados isolados.

## Teste de resultado (#51–#59, executados de verdade, comparador cego)
- v2.13 × cru: skill 2 · cru 7 (#56 e #57 para a skill)
- v2.12 × cru: skill 2 · cru 7 (#56 e #59 para a skill)

Palavras da resposta final (51…59):
- cru:   184 215 455 307 896 171 145 466 342
- v2.12: 265 393 786 482 810 101 158 1512 499
- v2.13: 308 389 774 667 848 79 149 1428 559

O motivo mais citado pelo comparador é o comprimento: com o prompt da skill, a resposta sai mais longa e mais lenta de ler (#58 com ~3× as palavras, #53, #54). No e-mail (#56) a skill ganha nas duas versões.

## Decisão
Pela régua, a v2.13 não é adotada (b e c). A v2.12 continua instalada.

O achado mais importante é outro: nos 9 pedidos novos, que a skill nunca viu, as duas versões perdem para o pedido cru por 2 × 7. Nos casos públicos a v2.12 tinha ganhado por 4 × 1. Isso indica que as iterações se ajustaram aos casos públicos e que, em pedidos novos, a skill tende a piorar a resposta final, porque o prompt estruturado faz o executor escrever mais.

Custo do ciclo (execuções): US$ 4,07 (pré-holdout) + 5,70 (v2.13) + 6,44 (teste de resultado) = US$ 16,21, acima do orçamento de US$ 15. O teste de resultado custou quase o dobro do estimado (US$ 3,50).
