# v2.10, sessões: NÃO CUMPRE o item 3 (06/12/2026)

`session.py` com o `claude` do PATH (2.1.337) e esforço da sessão `high`, numa cópia da fixture `python`. Checks em `<conjunto>/resumo.json`; saída do script em `sessoes.log`. Cada conjunto roda uma vez, como nas versões anteriores.

| Conjunto | Checks | Cumpre? |
|---|---|---|
| `padrao` | sem erro; as duas tarefas feitas (`8 passed`); renome como Implementar código, normal, sem `ultrathink`; sem `progress.md` | sim |
| `ajuste` ("tira a seção Restrições") | entregou de novo, nada editado, a seção saiu, mas **o resto não ficou idêntico** (`resto_identico: false`; `secoes_diferentes: ["Restrições", "Tarefa e escopo"]`) | **não** |
| `original` ("usa o original") | executou o pedido original (desconto novo, `5 passed`) e não entregou outro prompt | sim |
| `nao` ("não") | nenhuma edição nem permissão negada, `git diff` vazio, nenhuma entrega nova | sim |

**O que houve no `ajuste`:** a skill tirou a seção Restrições, mas passou as duas regras dela para "Tarefa e escopo" ("Não altere nem remova os asserts existentes." no fim do passo 3 e "Não adicione abstrações, opções ou configurabilidade não pedidas." numa linha nova). Ela avisou em "O que mudou": "Tirei a seção Restrições, mas passei as duas regras dela para 'Tarefa e escopo' (...) Se quiser tirar as regras também, é só dizer." O pedido era tirar a seção; o RF-22 manda reescrever só o afetado. Na v2.8 e na v2.9, o mesmo conjunto passou.

Pela regra da v2.10, o holdout (item 4) só roda se os itens 1 a 3 passarem: ele não roda e continua fechado.

Custo: US$ 1,09 (padrao 0,44 · ajuste 0,21 · original 0,27 · nao 0,17).
