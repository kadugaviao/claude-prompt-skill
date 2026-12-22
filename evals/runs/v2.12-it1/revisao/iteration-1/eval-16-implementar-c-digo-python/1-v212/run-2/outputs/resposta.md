**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Projeto `fretes` 0.3.0, Python >=3.12, pytest >=8 como dependência dev (`pyproject.toml`, `testpaths = ["tests"]`).
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto em valor do cupom (consultado em `fretes.db` via sqlite) e devolve `round(total, 2)`.
- O único teste é `tests/test_frete.py::test_sp`, que chama `calcula_frete("SP", 1)` e espera `12.0`.
- Em `src/` não há outro chamador de `calcula_frete`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`.

## Tarefa e escopo
1. Adicione o parâmetro de desconto percentual à `calcula_frete`, opcional e com padrão que não altere o resultado atual, para que as chamadas existentes continuem iguais.
2. Adicione testes para o novo parâmetro em `tests/test_frete.py`: sem desconto, com desconto, combinado com cupom (se der para testar sem `fretes.db`) e valor inválido.
Fora do escopo: mudar a lógica do cupom ou a consulta SQL dele, porque o pedido é só o desconto percentual.

## Restrições
- Não altere nem remova o `test_sp` existente.
- Não adicione abstrações, opções ou configurabilidade não pedidas.
- Mantenha o arredondamento final com `round(total, 2)`.

## Pronto quando
- `pytest` passa, com `test_sp` inalterado e os novos testes incluídos.
- `calcula_frete("SP", 1)` continua devolvendo `12.0`.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`; rodar `pytest`.
Pergunte antes de: instalar ou adicionar dependências; criar ou alterar `fretes.db`.
Suposições (diga se alguma estiver errada):
- confirme: nome `desconto_pct`, como último parâmetro, com padrão `0`.
- confirme: o valor é em pontos percentuais (`10` = 10%), não fração (`0.10`).
- confirme: o percentual incide sobre o total depois do desconto do cupom.
- confirme: valores fora de 0–100 levantam `ValueError`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Contexto tirado do código: assinatura atual, o único teste e o valor que ele espera (`12.0`).
- As decisões que o pedido deixa abertas (nome, escala, ordem em relação ao cupom, validação) estão em Suposições para você confirmar.
- A consulta do cupom ficou fora do escopo.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
