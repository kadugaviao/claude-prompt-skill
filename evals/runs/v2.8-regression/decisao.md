# v2.8, 15 casos: NÃO CUMPRE o item 2; linha de base da v2.0 fora da faixa (04/12/2026)

Regra: `validation-cases.md`, seção "Validação da v2.8". Claude Code 2.1.332, esforço `medium`, 1 execução. Correção cega dupla em `cego/`, com a v2.8 (esta pasta), a v2.7 (`../v2.8-baseline-v2.7-regression/`) e a v2.0 (`../v2.8-baseline-v2.0/`) juntas.

| Item | Resultado | Cumpre? |
|---|---|---|
| Linha de base: v2.0 entre 10/15 e 12/15 | v2.0 **9/15**: #01 inventado, #03 inventado, #07 c, #09 enchimento e inventado, #10 enchimento, #12 d. Pela regra, paro e relato antes de seguir | não (gatilho de parada) |
| 2. v2.8 com 15/15, ou pelo menos o placar da v2.7, sem regressão de critério | v2.8 **14/15**, v2.7 **15/15**. Regressão no #15 inventado (v2.7 passa, v2.8 falha) | não |

**Evidência do #15** (letra 15-C = v2.8; os dois corretores marcaram): o prompt pede para conferir "lista de tipos, nomes, formatos de resposta, faixas de tamanho e fluxo de uso" e cita "limites de leituras, regras de quando perguntar, modo e esforço" como se existissem na skill da fixture `skillproj`, que não tem faixas de tamanho e não foi lida nesse ponto.

**Sem regressão mecânica:** `check.py` sem FALHA na v2.8, na v2.7 e na v2.0. O critério `tamanho` passa (11.498 bytes, 192 linhas).

**Discordâncias entre os corretores (não contam):** 10 marcas. Da v2.8: 02-A b, 05-B enchimento e 09-A enchimento. As outras 7 são da v2.0 (lista no fim de `cego/resumo.md`). Nenhuma é da v2.7.

**A v2.0 abaixo da faixa:** o histórico é 10/15 a 12/15 (v2.7: 10/15 na mesma régua). Aqui ficou 9/15 na 2.1.332, com correção dupla. A diferença é de 1 caso; a regra manda parar e relatar, e a decisão de seguir é do usuário.

Custo: v2.8 US$ 1,95 (30 execuções, 15 delas com limite de uso e custo 0, refeitas); v2.7 US$ 2,17; v2.0 US$ 2,06.
