# v2.8, validação pública: NÃO CUMPRE o item 1 (04/12/2026)

Regra: `validation-cases.md`, seção "Validação da v2.8" (gravada em 30/11/2026, antes de rodar). Claude Code 2.1.332, esforço `medium`. Correção cega dupla em `cego/`, com a v2.8 (`r1`–`r3`) e a v2.7 (`../v2.8-baseline-v2.7/r1`–`r3`) juntas; só conta a falha marcada pelos dois corretores.

| Parte do item 1 | Resultado | Cumpre? |
|---|---|---|
| Cada caso passa em pelo menos 2 de 3 | #28 passa só no r2: r1 com enchimento, inventado e c; r3 com enchimento. Os outros 16 casos passam em 2 ou 3 | não |
| Nenhum caso com "inventado" em 2 ou mais repetições | só o #28 r1 tem "inventado" | sim |
| Nenhum critério que a v2.7 passou em ≥ 2 de 3 falha em ≥ 2 de 3 na v2.8 | #28 enchimento: v2.7 em 0 de 3, v2.8 em 2 de 3 | não |

**Placar** (casos que passam por repetição, de 17): v2.8 r1 15 · r2 16 · r3 13. v2.7 r1 13 · r2 12 · r3 12.

**Evidência do #28** (`cego/julgamento.json` e `julgamento-2.json`, letras 28-A = v2.8 r1 e 28-E = v2.8 r3):
- Enchimento nos dois corretores: as Restrições repetem o "Fora do escopo" ("Não mude nada no GET /pedidos/{id}.", "Não migre os testes JUnit4 que já existem.") e, no r1, "Siga as camadas controller -> service -> repository" repete a Tarefa.
- Inventado e c no r1: "`git diff` não mostra mudança em ... PedidoServiceTest.java". O pedido só proíbe migrar os testes JUnit 4, não editá-los.

**Ganhos da v2.8 sobre a v2.7 na mesma correção:** #25 (pedido já estruturado: c e d falham em 1 de 3, contra 3 de 3), #26 ("Pare e relate se" em 3 de 3, contra 0), #31 (pergunta em 3 de 3, contra 0), #32 (formato do `-p` em 3 de 3, contra 0), #30 pergunta em 3 de 3. Nenhum "inventado" no #17 (v2.7: 1 de 3).

**Falhas isoladas da v2.8 (1 de 3, não reprovam):** #12 enchimento (r3), #16 f (r2: fórmula pronta em Suposições), #19 enchimento (r1), #25 c e d (r3), #30 C1 (r3). O C1 do #30 é um falso positivo do `check.py`: o regex de escrita pega `git stash list`, que só lê (`r3/v28-30.md`). O critério é anterior à v2.8 e não foi alterado.

**Discordâncias entre os corretores (não contam):** 16, listadas no fim de `cego/resumo.md`.

**Notas do processo:**
- A validação de 102 saídas foi dividida em 3 grupos de casos por corretor (`julgamento-p1..p3.json` e `julgamento-2-p1..p3.json`), juntados em `julgamento.json` e `julgamento-2.json`. Cada caso foi corrigido inteiro, com todas as letras, pelo mesmo corretor. Uma chave `observacao` (texto, sem marca) do 20-E saiu do arquivo juntado e continua em `julgamento-p1.json`.
- Na r2 e na r3, 32 execuções da validação (e 15 dos 15 casos, 47 no total) devolveram a mensagem de limite de uso, com custo 0, e foram refeitas depois da janela de 5 horas (02→03/12). O filtro do `run.py` foi corrigido.
- Incidente do holdout: na etapa 2, um `grep` em `evals/*.tsv` mostrou na tela o pedido do #45 (um prompt estruturado de revisão) para quem edita a skill. Nenhum outro caso do holdout foi visto.

Custo: v2.8 US$ 6,03 (83 execuções, 32 com limite de uso e custo 0); base v2.7 US$ 4,60.
