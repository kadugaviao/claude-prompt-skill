**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual a `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto em valor do cupom (lido do SQLite `fretes.db`) e devolve `round(total, 2)`.
- Único teste: `tests/test_frete.py::test_sp`, que chama `calcula_frete("SP", 1)` e espera `12.0`.
- Projeto Python >=3.12, pytest configurado em `pyproject.toml` (`testpaths = ["tests"]`). `src/fretes/relatorio.py` não chama `calcula_frete`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `pyproject.toml`.

## Tarefa e escopo
1. Acrescente o parâmetro de desconto percentual a `calcula_frete`, opcional e com valor padrão que não altere o resultado atual.
2. Aplique o percentual sobre o total e arredonde no fim, como já é feito hoje.
3. Acrescente testes em `tests/test_frete.py` para o novo parâmetro: sem desconto, com desconto e com valor inválido.
Fora do escopo: a consulta SQL do cupom (montada com f-string) e o acesso a `fretes.db`, porque o pedido trata só do desconto percentual.

## Restrições
- Mantenha a ordem e os nomes dos parâmetros atuais, porque chamadas existentes não podem quebrar.
- Não altere `test_sp` nem o valor esperado.
- Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- `pytest` passa, com `test_sp` intacto e os novos testes passando.
- `calcula_frete("SP", 1)` continua devolvendo `12.0`.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`.
Pergunte antes de: mexer na lógica do cupom ou no banco `fretes.db`, adicionar dependências.
Suposições (diga se alguma estiver errada):
- confirme: o nome do parâmetro é `desconto_pct`, keyword com padrão `0`.
- confirme: o valor vai de 0 a 100 (ex.: `10` = 10%), e fora dessa faixa gera `ValueError`.
- confirme: o percentual é aplicado depois de abater o cupom.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Pus como suposições a confirmar o nome do parâmetro, a faixa de valores e a ordem em relação ao cupom.
- A consulta SQL do cupom, montada com f-string e vulnerável a SQL injection, ficou fora do escopo. Ela pode virar uma tarefa separada.
- "Sem quebrar os testes" virou critério verificável: `pytest` passando e `test_sp` sem alteração.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
