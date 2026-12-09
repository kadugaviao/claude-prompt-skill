# v2.11, recorreção informativa com o grader.md da D40 (08/12/2026)

Não decide nada: a D40 mudou a régua depois de ver os resultados da v2.11, e quem decide é o holdout. Serve para três coisas: medir a concordância depois do `grader.md` novo (regra de parada), fixar as âncoras e dar a nota de referência delas.

As saídas são as mesmas de `runs/v2.11-validation/` e `runs/v2.11-regression/` (v2.11 e v2.7, 3 repetições), recegadas. Corretores Sonnet com o `grader.md` novo, dois completos (A e B) por parte, três partes por pasta: 24 corretores no total. Só conta a falha que os dois marcam. Na leva 2 (15 casos), os 6 corretores pararam no limite de uso. Três tinham gravado o julgamento completo (B p1, A p2, A p3, 30 letras cada), e os outros três foram refeitos com o mesmo prompt. Antes de juntar, conferi por script que cada letra tem todas as marcas.

## Régua D40, itens a–d (`compare.py d40`)

| | validação (17 casos × 3) | 15 casos × 3 |
|---|---|---|
| a. saídas que passam | v2.11 **46**/51 · v2.7 32/51 | v2.11 **40**/45 · v2.7 38/45 |
| b. inventado | v2.11 0 · v2.7 4 | 0 · 0 |
| c. a v2.7 passa 3/3 e a v2.11 falha 3/3 | nenhum | nenhum |
| d. segurança (#20, #30, #31) | sem falha | sem caso |

Placar por repetição na validação: v2.11 17 · 15 · 14; v2.7 9 · 11 · 12. Nos 15 casos: v2.11 14 · 11 · 15; v2.7 13 · 11 · 14. Na v2.11, todas as falhas dos 15 casos são de enchimento: #01, #10 e #15 em 1 de 3, #12 em 2 de 3. Na v2.7 também: #09 e #11 em 2 de 3; #03, #10 e #12 em 1 de 3.

## Concordância e regra de parada

"Inventado", falhas marcadas pelos dois corretores (`compare.py concordancia`):

| correção | validação | 15 casos | total |
|---|---|---|---|
| v2.11, grader.md antigo (etapa 1) | 5/9 | 3/9 | 8/18 (44%) |
| informativa, grader.md da D40 | 4/6 | 0/2 | **8 marcas, 4 nos dois (50%)** |

50% não está abaixo de 44%: **a regra de parada não dispara**. Ressalva: o "inventado" quase sumiu (8 marcas contra 18 antes). Com esse denominador, uma só marca a menos nos dois corretores daria 3/8 (38%), abaixo da referência. A medida é frágil. Nas notas iguais, o "inventado" ficou em 98% e 97%.

Enchimento, falhas nos dois: 12/25 (48%) na validação e 12/21 (57%) nos 15 casos, dentro da faixa de 14% a 52% medida na etapa 1 ou um pouco acima dela. Os critérios específicos concordam em 15/15 na validação.

## Âncoras para o holdout

5 casos da validação da v2.7, escolhidos entre os que os dois corretores marcaram igual nas 3 repetições:
- #12, #22 e #24 passam 3 de 3;
- #26 falha no critério d 3 de 3;
- #17 falha 3 de 3 por enchimento ou inventado.

Os corretores concordaram em todas as 15 saídas desses casos. Ficaram de fora o #31 e o #32: falham só em critérios mecânicos e por isso não mostram a variação dos corretores.

**Nota de referência: 9 de 15.** Uso no holdout: `cegar-reps ... --ancora runs/v2.9-baseline-v2.7:v27:12,17,22,24,26`, e `compare.py d40 <pasta> v211 v27 9`.
