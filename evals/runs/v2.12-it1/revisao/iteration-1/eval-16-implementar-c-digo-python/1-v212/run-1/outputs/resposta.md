**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto fixo do cupom (lido do SQLite `fretes.db`) se houver cupom e retorna `round(total, 2)`.
- Projeto `fretes` 0.3.0, Python >=3.12, pytest >=8 (extra `dev`), `testpaths = ["tests"]` no `pyproject.toml`.
- O único teste hoje chama `calcula_frete("SP", 1)` e espera `12.0`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `pyproject.toml`.

## Tarefa e escopo
1. Acrescente o parâmetro `desconto_pct` com default `0`, depois de `cupom`, para manter compatíveis as chamadas posicionais que já existem.
2. Aplique o percentual sobre o total e mantenha o arredondamento final com `round(total, 2)`.
3. Adicione testes em `tests/test_frete.py` para: sem desconto (resultado igual ao de hoje), com desconto percentual, e com valor de desconto inválido.
Fora do escopo: a consulta do cupom ao SQLite e o `src/fretes/relatorio.py`, porque o pedido trata só do novo parâmetro.

## Restrições
- Não altere as asserções dos testes existentes, porque o pedido é não quebrá-los.
- Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- `pytest` passa, com os testes antigos inalterados e os novos testes incluídos.
- `calcula_frete("SP", 1)` continua retornando `12.0`.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`; instalar o próprio projeto em modo editável (`pip install -e '.[dev]'`) se o `pytest` não encontrar o pacote · Pergunte antes de: adicionar dependência nova.
Suposições (diga se alguma estiver errada):
- confirme: o desconto é em percentual de 0 a 100 (ex.: `10` = 10%), e não uma fração de 0 a 1.
- confirme: o percentual é aplicado depois de subtrair o cupom.
- confirme: valor fora de 0–100 levanta `ValueError`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Defini o nome do parâmetro (`desconto_pct`), o default `0` e a posição dele depois de `cupom` para manter as chamadas atuais funcionando. Deixei como suposições a confirmar a escala do percentual, a ordem em relação ao cupom e o que fazer com valor inválido.
- Usei `pytest` como critério de pronto e deixei a consulta SQL do cupom fora do escopo. Ela monta a query com f-string a partir de `cupom`, o que permite SQL injection; isso merece outra tarefa.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
