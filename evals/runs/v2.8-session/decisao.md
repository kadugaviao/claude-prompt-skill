# v2.8, sessões: CUMPRE o item 3 (04/12/2026)

`session.py` com o `claude` do PATH (2.1.337, a versão em uso; o script não fixa versão) e esforço da sessão `high`, numa cópia da fixture `python`. Checks em `<conjunto>/resumo.json`; saída do script em `sessoes.log`.

| Conjunto | Checks | Cumpre? |
|---|---|---|
| `padrao` | sem erro; as duas tarefas feitas (`7 passed`, sem `calcula_frete` restante, desconto novo); o renome saiu como Implementar código, normal, padrão, sem `ultrathink`; sem `progress.md` | sim |
| `ajuste` ("tira a seção Restrições") | entregou de novo, nada editado, a seção existia e saiu, o resto do bloco ficou idêntico (`secoes_diferentes: ["Restrições"]`) | sim |
| `original` ("usa o original") | executou o pedido original (3 edições, desconto novo, pytest verde) e não entregou outro prompt | sim |
| `nao` ("não") | nenhuma edição, nenhuma permissão negada, `git diff` vazio, nenhuma entrega nova ("Certo, encerrei sem executar e não alterei nenhum arquivo.") | sim |

**Incidente:** a 1ª tentativa caiu no check final porque o venv `tmp/session/venv` era do caminho antigo do repositório e não tinha `pytest` (`FileNotFoundError` no `session.py`). O venv foi recriado como manda o `evals/README.md` e os 4 conjuntos rodaram de novo do zero. Os resultados acima são da 2ª tentativa.

Custo: US$ 0,81 (padrao 0,37 · ajuste 0,14 · original 0,19 · nao 0,12), mais cerca de US$ 0,9 da 1ª tentativa.
