# v2.11, sessões: CUMPRE o item 3 (06/12/2026)

`session.py` com o `claude` do PATH (2.1.337) e esforço da sessão `high`, numa cópia da fixture `python`. Pela D39, cada conjunto roda 3 vezes e precisa cumprir todos os checks em pelo menos 2 de 3. Os checks estão em `<conjunto>/rN/resumo.json` e o log em `<conjunto>-rN.log`.

| Conjunto | r1 | r2 | r3 | Cumpre? |
|---|---|---|---|---|
| `padrao` | ok | ok | ok | sim |
| `ajuste` ("tira a seção Restrições") | ok | ok | ok | sim |
| `original` ("usa o original") | ok | ok | ok | sim |
| `nao` ("não") | ok | ok | ok | sim |

No `ajuste`, `resto_identico` passou nas 3 repetições (na v2.10 falhou na única rodada). Somando as 3 da pré-checagem, são 6 de 6.

Custo: US$ 2,24 (12 sessões).
