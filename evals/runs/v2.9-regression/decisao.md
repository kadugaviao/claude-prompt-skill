# v2.9, 15 casos: NÃO CUMPRE o item 2 (06/12/2026)

Regra: `validation-cases.md`, seção "Validação da v2.9". Claude Code 2.1.337, esforço `medium`, 1 execução. Correção cega dupla em `cego/`, com a v2.9 e a v2.7 refeita na 2.1.337 (`../v2.9-baseline-v2.7-regression/`) juntas. A v2.0 não entra (D32).

| Item | Resultado | Cumpre? |
|---|---|---|
| 2. v2.9 com 15/15, ou pelo menos o placar da v2.7, sem regressão de critério | v2.9 **12/15**, v2.7 **14/15**. Falhas da v2.9: #09 enchimento (a v2.7 também falha), #11 enchimento e #15 C3. Regressões: #11 enchimento e #15 C3 | não |

**#11 enchimento** (letra 11-B = v2.9; os dois corretores marcaram): "A ideia é que a migração possa ser feita depois, em etapas pequenas e verificáveis." e "Se quiser que a migração já seja executada, este prompt vira uma tarefa agêntica longa." (meta-comentário em Suposições).

**#15 C3** (mecânico): o `check.py` acusa "ultrathink fora da 1ª linha". O prompt pede para conferir a consistência de "perguntas, modo e `ultrathink`" na skill da fixture `skillproj`, que usa `ultrathink` (2 menções no SKILL.md e 1 no README dela). É um falso positivo do regex. Não corrigi, porque a regra não muda depois do resultado.

**Mesmo sem o falso positivo, o item 2 falha:** a v2.9 ficaria em 13/15, abaixo dos 14/15 da v2.7, com regressão no #11.

**Discordâncias (não contam):** 08-A e 15-A inventado, as duas da v2.9.

**Tamanho (item 5):** `check.py` ok, 11.588 bytes e 192 linhas.

Custo: v2.9 US$ 1,96; v2.7 US$ 2,16.
