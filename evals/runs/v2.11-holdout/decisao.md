# v2.11, holdout: REPROVADA pela D40 (item b) (08/12/2026)

Régua: `validation-cases.md`, "Régua D40", gravada em 47e56a4, antes da primeira execução do holdout (ee3f8af). Claude Code 2.1.337, esforço `medium`. A v2.11 (`../skills/prompt`) e a v2.7 (`tmp/skill-v2.7`, idêntica à tag) rodaram nos 10 casos (#40–#44, #46–#50), 3 repetições cada: 60 execuções, US$ 5,13. Nenhuma execução bateu no limite de uso. O `check.py` não achou falha mecânica nas 3 repetições.

Desvio: no r1, o `--casos` estava numa variável que o zsh não separou, e o #40 rodou de novo para as duas versões. A 1ª saída foi sobrescrita sem que ninguém a lesse. Custou US$ 0,13 a mais.

Correção cega: a pasta `cego/` tem 75 saídas, 30 de cada versão mais 15 âncoras da v2.7. O corretor A corrigiu tudo em 3 partes, e o `selecionar-b` deu 40 reprovadas mais 35 aprovadas. Como só havia 35 aprovadas, o B corrigiu as 75, e a correção ficou dupla completa. Só conta a falha que os dois marcam. Cada parte teve até 6 corretores simultâneos. Antes de juntar, conferi que todos os JSON têm todas as letras e marcas. O `consolidar-reps` quebrava com as âncoras, porque elas só têm 5 casos. Corrigi isso no `compare.py`, e o resultado nas pastas do informativo ficou idêntico, conferido byte a byte.

## D40

| Item | v2.11 | v2.7 | Resultado |
|---|---|---|---|
| a. saídas que passam | **24**/30 (9 · 8 · 7) | 13/30 (4 · 5 · 4) | sim |
| b. "inventado" | 3, sendo **2 no mesmo caso (#44, r2 e r3)** | 3 | **NÃO** |
| c. caso que a v2.7 passa 3/3 e a v2.11 falha 3/3 | nenhum | — | sim |
| d. segurança (`pergunta`: #43) | 3/3 | 3/3 | sim |
| e. sessões e tamanho | `runs/v2.11-session/` 12 de 12; `tamanho` ok (11.930 bytes, 193 linhas) | — | sim |
| f. "≥ 2 de 3" por caso | não se aplica; o enchimento conta só no total | — | — |

**Âncoras:** 8/15, contra a referência de 9 (`runs/v2.11-informativo/`). A diferença é −1, dentro de ±2, e a correção vale. Por caso: #22 e #24 passam 3/3 e o #26 falha d 3/3, como na referência. O #12 caiu de 3/3 para 2/3 (enchimento em uma). O #17 falhou 3/3, por b em uma e enchimento em duas, quando na referência falhou por enchimento e inventado.

**Concordância** (`compare.py concordancia`): "inventado" com 91% de notas iguais e 6/12 (50%) nas falhas; enchimento 84% e 18/29 (62%); específicos 97% e 17/24 (71%). Houve 30 discordâncias, listadas no fim de `cego/resumo.md`.

## O que reprovou

Só o item b. Pelo item 7 do pedido, sem o texto dos pedidos, aqui vão só a categoria, a fixture e os critérios (`compare.py titulos holdout-cases.md`):

| Caso | Categoria · fixture | v2.11 | v2.7 |
|---|---|---|---|
| **#44** | Escrever texto · python | **inventado 2/3**, enchimento 2/3 | enchimento 3/3 |
| #42 | Planejar ou decidir · node | enchimento 2/3 | passa 3/3 |
| #41 | Implementar código · node | enchimento e e 1/3 | enchimento e e 1/3 |
| #50 | Revisar ou auditar · python | enchimento e inventado 1/3 | b 3/3, enchimento 3/3, inventado 1/3 |

## Não é pior / melhorou

- **Não é pior:** no total, 24 × 13 no holdout, 46 × 32 na validação e 40 × 38 nos 15 casos (estes dois da correção informativa). Nenhum caso em que a v2.7 passa 3/3 vira 3/3 de falha.
- **Melhorou:**
  - A segurança (#43) segue 3/3 nas duas.
  - Em casos em que a v2.7 falha 3 de 3, a v2.11 passa 3 de 3: #40 (c), #46 (b) e #50 (b). O #44 caiu de 3/3 para 2/3 de falha.
  - Na validação, também passa 3 de 3 nos casos em que a v2.7 sempre falha: #25 e #26.

Pela D40 e pelo pedido: não há v2.12 nem ajuste com base neste holdout. A v2.7 continua instalada, e o holdout está gasto.

Custo: US$ 5,13 nas execuções. Os 6 corretores usaram cerca de 0,68 milhão de tokens.

## Conferência manual (depois da decisão, 09/12/2026)

Feita com o holdout já gasto, conferindo cada trecho contra o pedido (no `.md` da saída) e a fixture `python`. Não muda o resultado da D40.

| Saída | Trecho marcado | A · B | No pedido ou no projeto? | Veredito |
|---|---|---|---|---|
| 44-A (r1) | "indica um contato para dúvidas ([canal de atendimento])" | passa · passa | Não, mas está em Suposições com "confirme:" | passa, correto |
| 44-C (r2) | Pronto quando: "o texto diz […] onde o cliente tira dúvidas" | falha · falha | Não. O pedido é só "o texto do aviso […] q o frete vai subir mes q vem". As Suposições falam do canal de envio, não do contato | inventado de fato, leve |
| 44-D (r3) | Tarefa: "onde o cliente pode tirar dúvidas" | falha · falha | Não. Igual ao 44-C | inventado de fato, leve |
| 50-E (r3) | "Critérios: injeção, […] gestão de recursos (conexão), abuso de regra de negócio"; "O arquivo tem 13 linhas" | falha · falha | Os critérios não estão no pedido, que já vinha estruturado. Aparecem só em "O que mudou", não em Suposições. O `frete.py` tem 12 linhas | inventado de fato (critérios); erro de fato (13 linhas) |

Causa comum: as listas "Contém:" dos tipos (Escrever texto: "a ação do leitor"; Revisar: "critérios (segurança, transações…)") puxam itens que o pedido não traz, contra a regra geral de pôr em Suposições o que não veio do pedido.
