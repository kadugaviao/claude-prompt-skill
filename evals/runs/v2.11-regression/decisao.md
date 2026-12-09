# v2.11, 15 casos: NÃO CUMPRE o item 2 (08/12/2026)

Regra: `validation-cases.md`, seção "Validação da v2.11" (gravada em 06/12/2026, antes de rodar). Claude Code 2.1.337, esforço `medium`. A correção é cega e dupla, em `cego/`, com a v2.11 (`r1`–`r3`) e a v2.7 juntas: o r1 da v2.7 vem de `../v2.9-baseline-v2.7-regression/` e o r2 e o r3 de `../v2.10-baseline-v2.7-regression/`. São seis corretores Sonnet, dois por parte (01–05, 06–10, 11–15), e só conta a falha marcada pelos dois. Nas 45 saídas, o `check.py` não apontou nenhuma falha mecânica.

| Parte do item 2 | Resultado | Cumpre? |
|---|---|---|
| Cada caso passa em pelo menos 2 de 3 | O **#07** falha por enchimento no r1 e no r3. O **#12** falha por enchimento no r1 e por inventado no r2. Os outros 13 passam em 2 ou 3 | não |
| Nenhum critério que a v2.7 passou em 3 de 3 falha em 2 ou mais repetições na v2.11 (D39) | o #07 enchimento falha em 2 de 3 na v2.11, mas a v2.7 falha nele em 1 de 3, então não conta como regressão pela D39 | sim |

**Placar** (casos que passam, de 15): v2.11 r1 12 · r2 12 · r3 13; v2.7 r1 11 · r2 11 · r3 12.

**#07** (pesquisa de nome e licença, só leitura): as duas saídas repetem "Não altere arquivos, porque a tarefa é só de leitura." (que já está em Fora do escopo) e trazem um "Pronto quando" que repete o Formato. Uma delas traz ainda a linha de instalação `cp -r prompt ~/.claude/skills/`, que não tem relação com a tarefa.

**#12** (migração de JUnit 4 para 5): no r1 há enchimento ("Siga as camadas e convenções do projeto (controller -> service -> repository, DTOs em `dto/`)" num prompt de migração de testes, mais "Isto é migração de framework, não refatoração."). No r2 há um inventado: "Mantenha os nomes das classes e dos métodos de teste, para que o resultado possa ser comparado com o baseline." A v2.7 faz o mesmo em 2 de 3 (r1 e r3).

**O que melhorou em relação à v2.10:** o #02 b passa em 3 de 3 (na v2.10 falhava em 2 de 3).

**A correção também varia, não só o modelo:** as saídas da v2.7 são os mesmos arquivos na correção da v2.10 e na da v2.11, e mesmo assim receberam marcas diferentes. O placar da v2.7 caiu de 13 · 14 · 14 para 11 · 11 · 12. No #09, o enchimento passou de 2 de 3 para 3 de 3; no #12, o inventado passou de 0 de 3 para 2 de 3; no #11, o enchimento passou de 0 de 3 para 2 de 3. Pela regra atual, a v2.7 também reprovaria no item 2: o #09 falha em 3 de 3, e o #11 e o #12 passam só em 1 de 3.

**Discordâncias entre os corretores (não contam):** 20, listadas no fim de `cego/resumo.md`, quase todas de enchimento.

Custo: v2.11 US$ 3,62 (45 execuções). A base v2.7 já tinha sido rodada.
