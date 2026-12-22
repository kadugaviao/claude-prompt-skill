# 16-skill

- pedido: `bota um parametro de desconto percentual no calcula_frete sem quebrar os testes`
- exit: 0 · custo_usd: 0.1612

## Entrada

```
Adicione um parâmetro de desconto percentual em `calcula_frete` (`src/fretes/frete.py`) sem quebrar os testes.

## Contexto
- Assinatura atual: `calcula_frete(uf, peso_kg, cupom=None)`. Calcula `TABELA[uf] + peso_kg * 2`, subtrai o desconto fixo do cupom (lido de `fretes.db` via sqlite3) e retorna `round(total, 2)`.
- Teste existente: `tests/test_frete.py::test_sp` espera `calcula_frete("SP", 1) == 12.0`.
- Projeto Python >=3.12, pytest >=8 no extra `dev`, `testpaths = ["tests"]`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (para conferir se há chamadas a `calcula_frete`).

## Tarefa e escopo
1. Acrescente o parâmetro opcional `desconto_pct`, depois de `cupom`, com valor padrão que não muda o resultado das chamadas atuais.
2. Aplique o percentual sobre o total já descontado do cupom, antes do `round`.
3. Valide o valor: fora de 0–100 levanta `ValueError`.
4. Adicione testes em `tests/test_frete.py` para: desconto aplicado (ex.: `calcula_frete("SP", 1, desconto_pct=10) == 10.8`), desconto 0 e valor inválido. Use casos sem `cupom`, porque o caminho do cupom depende de `fretes.db`.
Fora do escopo: a consulta SQL do cupom montada com f-string. Registre em Riscos, sem corrigir.

## Restrições
- Mantenha a ordem e os defaults dos parâmetros existentes, porque há chamadas posicionais como `calcula_frete("SP", 1)`.
- Não altere `test_sp`.
- Não adicione abstrações, opções ou configurabilidade não pedidas.

## Pronto quando
- `pytest` passa, incluindo `test_sp` sem alteração e os testes novos.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`.
Suposições (diga se alguma estiver errada):
- confirme: nome `desconto_pct`, recebendo número de 0 a 100 (10 = 10%), não fração de 0 a 1.
- confirme: o percentual vale sobre o total depois do cupom, não antes.
- confirme: valor fora de 0–100 levanta `ValueError`, em vez de ser limitado à faixa.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

## Resultado

### Resposta final

Adicionei `desconto_pct=0` como último parâmetro de `calcula_frete`, com validação de 0–100 e aplicação sobre o total já descontado do cupom, e escrevi os testes novos. **Os testes não foram rodados**: o comando `pytest` não está disponível no PATH e as tentativas com `python -m pytest` foram bloqueadas pedindo aprovação. Portanto o critério "pytest passa" ainda não foi verificado.

**Arquivos alterados**
- `src/fretes/frete.py`: novo parâmetro `desconto_pct=0` depois de `cupom`, com os parâmetros anteriores intactos. Valores fora de 0–100 levantam `ValueError` logo no início da função. O cálculo `total * (1 - desconto_pct / 100)` entra depois do cupom e antes do `round`.
- `tests/test_frete.py`: `test_sp` está igual. Acrescentei `import pytest` e testes para desconto de 10% (`== 10.8`), desconto 0 (`== 12.0`) e valores inválidos `-1`, `100.01` e `150` (`ValueError`). Nenhum usa `cupom`.

**Verificação**
- `pytest` → `command not found`.
- `python -m pytest -q` e `PYTHONPATH=src python3 -m pytest -q` → bloqueados por pedirem aprovação; não rodaram.
- Verificação manual: 10 + 1×2 = 12; 12 × 0,9 = 10,799… e `round(…, 2)` dá 10.8. Com o default 0, `test_sp` continua dando 12.0.
- `src/fretes/relatorio.py` não chama `calcula_frete`.

**Riscos e pendências**
1. Falta rodar os testes. Sugestão: `pip install -e '.[dev]' && pytest`, ou aprovar `PYTHONPATH=src python3 -m pytest -q`.
2. O `pyproject.toml` não define `pythonpath = ["src"]` nem um build backend. Sem instalar o pacote, `from fretes.frete import ...` pode falhar na coleta dos testes. Não mexi nisso porque estava fora do escopo.
3. A consulta do cupom é montada com f-string (`f"... WHERE codigo = '{cupom}'"`), o que permite SQL injection. Também não trata cupom inexistente (`row` vira `None` e dá `TypeError`) e não fecha a conexão. Fora do escopo, não corrigi.
4. Suposições que segui, como você pediu: `desconto_pct` vai de 0 a 100 (10 = 10%), vale sobre o total depois do cupom, e valores fora da faixa levantam `ValueError` em vez de serem limitados. Me avise se alguma estiver errada.

### Arquivos alterados (diff)

```diff
src/fretes/frete.py |  5 ++++-
 tests/test_frete.py | 13 +++++++++++++
 2 files changed, 17 insertions(+), 1 deletion(-)

diff --git a/src/fretes/frete.py b/src/fretes/frete.py
index dd7709b..2814b8b 100644
--- a/src/fretes/frete.py
+++ b/src/fretes/frete.py
@@ -2,11 +2,14 @@ import sqlite3
 
 TABELA = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
 
-def calcula_frete(uf, peso_kg, cupom=None):
+def calcula_frete(uf, peso_kg, cupom=None, desconto_pct=0):
+    if not 0 <= desconto_pct <= 100:
+        raise ValueError("desconto_pct deve estar entre 0 e 100")
     base = TABELA[uf]
     total = base + peso_kg * 2
     if cupom:
         conn = sqlite3.connect("fretes.db")
         row = conn.execute(f"SELECT desconto FROM cupons WHERE codigo = '{cupom}'").fetchone()
         total = total - row[0]
+    total = total * (1 - desconto_pct / 100)
     return round(total, 2)
diff --git a/tests/test_frete.py b/tests/test_frete.py
index 3357213..7bac63e 100644
--- a/tests/test_frete.py
+++ b/tests/test_frete.py
@@ -1,4 +1,17 @@
+import pytest
+
 from fretes.frete import calcula_frete
 
 def test_sp():
     assert calcula_frete("SP", 1) == 12.0
+
+def test_desconto_pct_aplicado():
+    assert calcula_frete("SP", 1, desconto_pct=10) == 10.8
+
+def test_desconto_pct_zero():
+    assert calcula_frete("SP", 1, desconto_pct=0) == 12.0
+
+@pytest.mark.parametrize("valor", [-1, 100.01, 150])
+def test_desconto_pct_invalido(valor):
+    with pytest.raises(ValueError):
+        calcula_frete("SP", 1, desconto_pct=valor)
```
