**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Total = `TABELA[uf] + peso_kg * 2`, menos o desconto fixo do cupom (lido de `fretes.db`), com `round(total, 2)` no fim.
- Único teste: `tests/test_frete.py::test_sp`, que espera `calcula_frete("SP", 1) == 12.0`.
- Projeto Python >=3.12, pytest >=8 no extra `dev`, `testpaths = ["tests"]`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (confira se chama `calcula_frete`).

## Tarefa e escopo
1. Acrescente o parâmetro `desconto_pct` depois de `cupom`, com padrão que não altere o resultado atual (0), para que as chamadas existentes, posicionais ou nomeadas, continuem funcionando.
2. Aplique o percentual sobre o total já descontado do cupom, antes do `round`.
3. Valide: fora de 0 a 100 levanta `ValueError`.
4. Adicione testes em `tests/test_frete.py` para: desconto aplicado (ex.: SP, 1 kg, 10% → 10.8), 0% igual ao valor sem desconto, valores inválidos (-1, 101) levantando `ValueError`. Os testes novos não usam `cupom`, porque ele depende de `fretes.db`.

Fora do escopo: a consulta SQL do cupom e a conexão com o banco, porque o pedido trata só do desconto percentual. Não adicione abstrações, opções ou configurabilidade não pedidas.

## Restrições
- Não altere `test_sp` nem a ordem dos parâmetros existentes, porque o pedido é não quebrar os testes.

## Pronto quando
- `pytest` passa, com `test_sp` intacto e os testes novos (instale com `pip install -e '.[dev]'` se o import de `fretes` falhar).

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`, instalar o projeto em modo editável. · Pergunte antes de: adicionar dependência nova.
Suposições (diga se alguma estiver errada):
- confirme: nome `desconto_pct`, valor em pontos percentuais (10 = 10%), não em fração (0.10).
- confirme: o percentual é aplicado depois do desconto do cupom, não antes.
- confirme: 0–100 é a faixa válida e fora dela levanta `ValueError`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Defini o nome, o padrão, a ordem em relação ao cupom e a validação. Cada escolha está marcada com "confirme:" para você revisar.
- O critério "sem quebrar os testes" virou `pytest` passando com `test_sp` intacto, mais testes novos para o desconto.
- Deixei a consulta SQL do cupom fora do escopo. Ela monta a query com f-string a partir de `cupom`, o que permite SQL injection. Vale tratar isso numa tarefa separada.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
