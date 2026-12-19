**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `def calcula_frete(uf, peso_kg, cupom=None)`. O total é `TABELA[uf] + peso_kg * 2`; se houver `cupom`, subtrai um valor fixo lido da tabela `cupons` em `fretes.db` (sqlite3); o retorno é `round(total, 2)`.
- Hoje a função só é chamada em `tests/test_frete.py` (`calcula_frete("SP", 1) == 12.0`).
- Projeto Python >=3.12, pytest >=8 (extra `dev`), `testpaths = ["tests"]` no `pyproject.toml`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (para ver se usa o cálculo de frete por outro caminho).

## Tarefa e escopo
1. Acrescente o parâmetro `desconto_pct` com default `0`, depois de `cupom`, para que as chamadas atuais, posicionais ou nomeadas, continuem funcionando.
2. Aplique o desconto como porcentagem sobre o total, antes do `round(total, 2)`.
3. Valide: um valor fora de 0–100 lança `ValueError`.
4. Adicione testes em `tests/test_frete.py`: sem desconto (resultado igual ao de hoje), com desconto (ex.: 10% sobre `"SP", 1`), 0%, 100% e valor inválido.
Fora do escopo: a consulta SQL do cupom e a conexão sqlite, porque o pedido é só o desconto percentual. Se notar problemas nelas, cite em Riscos.

## Restrições
- Não altere nem remova os asserts existentes, porque o pedido é não quebrar os testes.
- Não adicione abstrações, opções ou configurabilidade que não foram pedidas.

## Pronto quando
- `pytest` passa, com o teste atual inalterado e os testes novos.
- `calcula_frete("SP", 1)` continua retornando `12.0`.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`.
Pergunte antes de: instalar ou adicionar dependências; mexer em `fretes.db`.
Suposições (diga se alguma estiver errada):
- confirme: o nome do parâmetro é `desconto_pct`, e o valor vem em pontos percentuais (10 = 10%), não em fração (0.10).
- confirme: com cupom e percentual juntos, o cupom é subtraído primeiro e o percentual incide sobre o que sobra.
- confirme: um valor fora de 0–100 lança `ValueError`, em vez de ser limitado à faixa.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Deixei em Suposições, para você confirmar, o nome do parâmetro, a escala (10 ou 0.10), a ordem entre cupom e percentual, e a validação.
- A consulta SQL do cupom, que é montada com f-string, ficou fora do escopo. O executor pode citá-la nos riscos, mas não deve alterá-la.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
