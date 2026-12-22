**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Hoje o total é `TABELA[uf] + peso_kg * 2`, menos o desconto do cupom (que vem do SQLite `fretes.db`), arredondado com `round(total, 2)`.
- O único teste é `tests/test_frete.py::test_sp`, que chama `calcula_frete("SP", 1)` só com argumentos posicionais e espera `12.0`.
- Projeto Python >=3.12, pytest >=8 nos extras `dev`, `testpaths = ["tests"]` no `pyproject.toml`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (para ver se ele chama a função).

## Tarefa e escopo
1. Acrescente o novo parâmetro ao final da assinatura, com valor padrão que não muda o resultado de hoje. Assim as chamadas que já existem continuam funcionando.
2. Aplique o percentual sobre o total e mantenha o arredondamento para 2 casas.
3. Adicione testes em `tests/test_frete.py` para: desconto zero/padrão, um desconto comum (ex.: 10%), desconto junto com cupom e valor inválido.
Fora do escopo: mudar a consulta de cupom, a conexão SQLite ou a `TABELA`, porque o pedido é só o desconto percentual.

## Restrições
- Não altere o `test_sp` existente.
- Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- `pytest` passa, incluindo `test_sp` sem alteração e os testes novos.
- `calcula_frete("SP", 1)` continua retornando `12.0`.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`.
Pergunte antes de: adicionar dependências ou mexer em `fretes.db`.
Suposições (diga se alguma estiver errada):
- confirme: nome `desconto_pct`, valor padrão `0`, em pontos percentuais (10 = 10%).
- confirme: o percentual entra depois do cupom, ou seja, sobre o total já descontado.
- confirme: valores fora de 0–100 levantam `ValueError`.
- confirme: nos testes com cupom, use mock ou monkeypatch no lugar de um `fretes.db` de verdade.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Pelo que li no código, o prompt agora inclui a assinatura atual e o `test_sp`, e define como critério de pronto o `pytest` passando com o resultado atual preservado.
- O nome do parâmetro, a ordem em relação ao cupom e a validação ficaram como suposições para você confirmar.
- A consulta SQL do cupom ficou fora do escopo. Ela monta o SQL com f-string direto do `cupom`, o que abre risco de SQL injection. Vale tratar isso numa tarefa separada.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
