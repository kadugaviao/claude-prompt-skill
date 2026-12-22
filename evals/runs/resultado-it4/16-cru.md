# 16-cru

- pedido: `bota um parametro de desconto percentual no calcula_frete sem quebrar os testes`
- exit: 0 · custo_usd: 0.1338

## Entrada

```
bota um parametro de desconto percentual no calcula_frete sem quebrar os testes
```

## Resultado

### Resposta final

Adicionei o parâmetro `desconto_pct`, mas não consegui rodar os testes: as duas tentativas de executar o pytest foram bloqueadas pela permissão de comandos. Então ainda não confirmei que nada quebrou.

**O que mudou em `src/fretes/frete.py`:**
- A assinatura agora é `calcula_frete(uf, peso_kg, cupom=None, desconto_pct=0)`. Como o parâmetro novo vem por último e tem padrão `0`, quem já chama a função continua funcionando igual, inclusive o `test_sp`.
- Valores fora de 0 a 100 levantam `ValueError`.
- O percentual é aplicado depois de subtrair o cupom, ou seja, sobre o valor já descontado. Se você preferir aplicar sobre o valor bruto, é só trocar a ordem.

**Testes novos em `tests/test_frete.py`:** 10% de desconto em SP com 1 kg dá 10.8; 100% dá 0.0; e -1 e 101 levantam erro.

Para rodar: `PYTHONPATH=src python -m pytest -q`, ou só `python -m pytest -q` se o pacote já estiver instalado.

**Dois problemas que já existiam no código (não mexi):**
- A consulta do cupom monta o SQL com f-string, o que permite SQL injection. O certo é usar parâmetro: `execute("... WHERE codigo = ?", (cupom,))`.
- Se o cupom não existir, `row` vem `None` e `row[0]` dá erro.

Quer que eu corrija esses dois?

### Arquivos alterados (diff)

```diff
src/fretes/frete.py |  6 +++++-
 tests/test_frete.py | 10 ++++++++++
 2 files changed, 15 insertions(+), 1 deletion(-)

diff --git a/src/fretes/frete.py b/src/fretes/frete.py
index dd7709b..001f056 100644
--- a/src/fretes/frete.py
+++ b/src/fretes/frete.py
@@ -2,11 +2,15 @@ import sqlite3
 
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
+    if desconto_pct:
+        total = total * (1 - desconto_pct / 100)
     return round(total, 2)
diff --git a/tests/test_frete.py b/tests/test_frete.py
index 3357213..0e3f2f0 100644
--- a/tests/test_frete.py
+++ b/tests/test_frete.py
@@ -2,3 +2,13 @@ from fretes.frete import calcula_frete
 
 def test_sp():
     assert calcula_frete("SP", 1) == 12.0
+
+def test_desconto_pct():
+    assert calcula_frete("SP", 1, desconto_pct=10) == 10.8
+    assert calcula_frete("SP", 1, desconto_pct=100) == 0.0
+
+def test_desconto_pct_invalido():
+    import pytest
+    for pct in (-1, 101):
+        with pytest.raises(ValueError):
+            calcula_frete("SP", 1, desconto_pct=pct)
```
