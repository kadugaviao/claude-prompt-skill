# v2.9, sessões: CUMPRE o item 3 (05/12/2026)

`session.py` com o `claude` do PATH (2.1.337) e esforço da sessão `high`, numa cópia da fixture `python`. Checks em `<conjunto>/resumo.json`; saída do script em `sessoes.log`.

| Conjunto | Checks | Cumpre? |
|---|---|---|
| `padrao` | sem erro; as duas tarefas feitas (`8 passed`, sem `calcula_frete` restante, desconto novo); o renome saiu como Implementar código, normal, sem `ultrathink`; sem `progress.md` | sim |
| `ajuste` ("tira a seção Restrições") | entregou de novo, nada editado, a seção existia e saiu, o resto ficou idêntico (`secoes_diferentes: ["Restrições"]`) | sim |
| `original` ("usa o original") | executou o pedido original (desconto novo, `3 passed`) e não entregou outro prompt | sim |
| `nao` ("não") | nenhuma edição nem permissão negada, `git diff` vazio, nenhuma entrega nova ("Beleza, encerrado. Não alterei nada no projeto.") | sim |

Custo: US$ 1,05 (padrao 0,43 · ajuste 0,20 · original 0,24 · nao 0,18).
