# v2.11, pré-checagem: PASSA (06/12/2026)

Regra: `validation-cases.md`, "Validação da v2.11", seção Pré-checagem. Para a rodada completa seguir, nem o #02 nem a sessão `ajuste` podem falhar em 2 ou mais de 3 repetições.

| Item | Resultado | Passa? |
|---|---|---|
| #02 × 3 (`c02/`, correção cega dupla em `c02/cego/`) | o critério a passa nas 3 repetições. O b falha só no r3, com a opção "São diferenças entre o `README.md` e a skill, como tipos de tarefa ou formatos descritos de jeitos diferentes.", afirmada sem ter lido `SKILL.md` nem `tipos.md`. Os dois corretores marcaram essa falha | sim (1 de 3) |
| sessão `ajuste` × 3 (`ajuste/r1`–`r3`) | todos os checks passam nas 3 repetições, inclusive `resto_identico` e `tirou_restricoes` | sim (0 de 3) |

O r1 e o r2 do #02 só oferecem opções abertas ("cole a lista", "diga quais"). Na v2.10, as 3 repetições afirmavam divergências. Custo: #02 US$ 0,22; sessões US$ 0,62.
