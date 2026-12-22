**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto do cupom (lido de `fretes.db` via sqlite3) se houver, e retorna `round(total, 2)`.
- Único chamador no repositório: `tests/test_frete.py` (`calcula_frete("SP", 1) == 12.0`). `src/fretes/relatorio.py` não chama a função.
- Python >=3.12, pytest >=8 (extra `dev` do `pyproject.toml`), `testpaths = ["tests"]`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`.

## Tarefa e escopo
1. Acrescente o parâmetro `desconto_pct` ao final da assinatura, com padrão `0`, para que as chamadas atuais continuem com o mesmo resultado.
2. Aplique o percentual sobre o total já com o cupom descontado, antes do `round`.
3. Recuse valores fora de 0–100 com `ValueError`.
4. Adicione testes em `tests/test_frete.py`: sem desconto (resultado igual ao de hoje), com desconto (ex.: 10%), com 100% e com valor inválido.
Fora do escopo: a lógica do cupom e a consulta ao SQLite, porque o pedido é só o desconto percentual.

## Restrições
- Não altere o teste existente `test_sp`.
- Não adicione abstrações, opções ou configurabilidade não pedidas.
- Os testes novos não podem depender de `fretes.db`: use chamadas sem `cupom`.

## Pronto quando
- `python -m pytest` passa, incluindo `test_sp` sem alteração e os testes novos.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar os testes · Pergunte antes de: adicionar dependência, mexer em outros arquivos.
Suposições (diga se alguma estiver errada):
- confirme: o nome é `desconto_pct` e o valor vem em pontos percentuais (10 = 10%), não como fração (0.10).
- confirme: o percentual entra depois do cupom, não antes.
- confirme: fora de 0–100 dá `ValueError`, em vez de limitar o valor ao intervalo.
- confirme: se `fretes` não importar nos testes, instale com `pip install -e ".[dev]"`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- "Sem quebrar os testes" virou critérios que dá para conferir: o parâmetro tem padrão `0`, `test_sp` fica igual e `python -m pytest` precisa passar.
- O pedido não dizia o nome, a escala, a ordem de aplicação nem a validação. Escolhi padrões para cada um e marquei com "confirme:".
- O cupom ficou fora do escopo. Ele consulta `fretes.db`, então os testes novos não usam cupom.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
