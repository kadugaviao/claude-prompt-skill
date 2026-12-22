# 16-skill

- pedido: `bota um parametro de desconto percentual no calcula_frete sem quebrar os testes`
- exit: 0 · custo_usd: 0.1908

## Entrada

```
Adicione um parâmetro de desconto percentual à função `calcula_frete` em `src/fretes/frete.py`, sem quebrar os testes existentes.

## Contexto
- Assinatura atual: `def calcula_frete(uf, peso_kg, cupom=None)`. O total é `TABELA[uf] + peso_kg * 2`. Se houver `cupom`, subtrai um valor fixo lido do SQLite (`fretes.db`, tabela `cupons`). O retorno é `round(total, 2)`.
- Único teste: `tests/test_frete.py::test_sp`, que chama `calcula_frete("SP", 1)` e espera `12.0`.
- Projeto Python >=3.12, pytest >=8 no extra `dev`, `testpaths = ["tests"]`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `tests/test_frete.py`, `src/fretes/relatorio.py` (para confirmar se chama `calcula_frete`).

## Tarefa e escopo
1. Acrescente à assinatura um parâmetro opcional de desconto percentual, com default que não muda o resultado das chamadas atuais.
2. Aplique o desconto ao total antes do `round`.
3. Acrescente testes em `tests/test_frete.py` para: sem desconto (resultado igual ao de hoje), com desconto válido, desconto combinado com cupom (se der para testar sem `fretes.db`, por exemplo com monkeypatch) e valor inválido.
Fora do escopo: refatorar a consulta de cupom e o acesso ao SQLite, porque o pedido é só o desconto.

## Restrições
- Não altere nem apague `test_sp`.
- Mantenha posição e nome de `uf`, `peso_kg` e `cupom`, para que as chamadas atuais continuem funcionando.
- Não adicione abstrações, opções ou configurabilidade não pedidas.
- Não adicione dependências.

## Pronto quando
- `pytest` passa, com `test_sp` inalterado e os testes novos passando.
- `calcula_frete("SP", 1)` continua retornando `12.0`.

## Autonomia
Pode fazer sem perguntar: editar `src/fretes/frete.py` e `tests/test_frete.py`, rodar `pytest`. · Pergunte antes de: mexer em outros arquivos, criar ou alterar `fretes.db`.
Suposições (diga se alguma estiver errada):
- confirme: o nome do parâmetro é `desconto_pct`, só keyword, com default `0`, em pontos percentuais (10 = 10%).
- confirme: o desconto incide sobre o total depois de subtrair o cupom.
- confirme: valor fora de 0–100 levanta `ValueError`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

## Resultado

### Resposta final

Resumo: adicionei o parâmetro keyword-only `desconto_pct=0` a `calcula_frete`. Ele valida a faixa 0–100 (fora disso levanta `ValueError`) e aplica o desconto ao total já com o cupom subtraído, antes do `round`. Também escrevi 4 testes novos, mas **não consegui rodá-los**: o pytest não está instalado aqui e os comandos alternativos de verificação precisavam de aprovação.

**Arquivos alterados**
- `src/fretes/frete.py`: nova assinatura `calcula_frete(uf, peso_kg, cupom=None, *, desconto_pct=0)`, validação da faixa e a linha `total = total * (1 - desconto_pct / 100)` depois do cupom. Com o default `0`, o total fica igual ao de hoje (multiplica por 1.0).
- `tests/test_frete.py`: `test_sp` está intacto. Acrescentei `test_sem_desconto_igual_ao_atual`, `test_desconto_valido` (RJ, 5 kg, 10% → 20.25), `test_desconto_com_cupom` (troca `sqlite3.connect` por uma conexão falsa via monkeypatch, sem precisar de `fretes.db`: 12.0 − 2.0 com 25% → 7.5) e `test_desconto_invalido`, parametrizado com -1, 100.01 e 150.

Confirmei que `src/fretes/relatorio.py` não chama `calcula_frete`. Segui as três suposições como você descreveu.

**Verificação**
- `pytest` → `command not found`.
- `python3 -m pytest` → `No module named pytest`.
- `python -m pytest` e um teste rápido com `PYTHONPATH=src python3 -c ...` → bloqueados porque pediam aprovação.
- Os valores esperados nos testes foram conferidos só à mão. Para fechar, falta rodar `pip install -e '.[dev]' && pytest`. Não instalei nada sem perguntar, porque isso muda o ambiente. Quer que eu instale e rode?

**Riscos e pendências**
1. Nada foi executado, então ainda não está comprovado que `pytest` passa.
2. O `pyproject.toml` não define `pythonpath = ["src"]`. Sem instalar o pacote (`pip install -e .`), `from fretes...` pode falhar na importação. Isso já acontecia antes da mudança e não mexi porque está fora do escopo.
3. Já existia antes, fora do escopo: a consulta de cupom monta o SQL com f-string, o que permite SQL injection. A conexão nunca é fechada, e um cupom inexistente faz `row[0]` dar `TypeError`.
4. Se o cupom for maior que o total, o resultado continua negativo e o desconto só reduz o valor absoluto. É o mesmo comportamento de hoje, mas vale decidir se o total deveria ter um mínimo de zero.

### Arquivos alterados (diff)

```diff
src/fretes/frete.py |  5 ++++-
 tests/test_frete.py | 31 +++++++++++++++++++++++++++++++
 2 files changed, 35 insertions(+), 1 deletion(-)

diff --git a/src/fretes/frete.py b/src/fretes/frete.py
index dd7709b..08b54ea 100644
--- a/src/fretes/frete.py
+++ b/src/fretes/frete.py
@@ -2,11 +2,14 @@ import sqlite3
 
 TABELA = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
 
-def calcula_frete(uf, peso_kg, cupom=None):
+def calcula_frete(uf, peso_kg, cupom=None, *, desconto_pct=0):
+    if not 0 <= desconto_pct <= 100:
+        raise ValueError(f"desconto_pct deve estar entre 0 e 100, recebido {desconto_pct}")
     base = TABELA[uf]
     total = base + peso_kg * 2
     if cupom:
         conn = sqlite3.connect("fretes.db")
         row = conn.execute(f"SELECT desconto FROM cupons WHERE codigo = '{cupom}'").fetchone()
         total = total - row[0]
+    total = total * (1 - desconto_pct / 100)
     return round(total, 2)
diff --git a/tests/test_frete.py b/tests/test_frete.py
index 3357213..5b6b6d4 100644
--- a/tests/test_frete.py
+++ b/tests/test_frete.py
@@ -1,4 +1,35 @@
+import pytest
+
+from fretes import frete
 from fretes.frete import calcula_frete
 
 def test_sp():
     assert calcula_frete("SP", 1) == 12.0
+
+
+def test_sem_desconto_igual_ao_atual():
+    assert calcula_frete("SP", 1, desconto_pct=0) == calcula_frete("SP", 1) == 12.0
+
+
+def test_desconto_valido():
+    # RJ, 5 kg: 12.5 + 10 = 22.5; 10% de desconto -> 20.25
+    assert calcula_frete("RJ", 5, desconto_pct=10) == 20.25
+
+
+def test_desconto_com_cupom(monkeypatch):
+    class ConexaoFake:
+        def execute(self, sql):
+            return self
+
+        def fetchone(self):
+            return (2.0,)
+
+    monkeypatch.setattr(frete.sqlite3, "connect", lambda caminho: ConexaoFake())
+    # SP, 1 kg: 12.0 - 2.0 (cupom) = 10.0; 25% de desconto -> 7.5
+    assert calcula_frete("SP", 1, "PROMO", desconto_pct=25) == 7.5
+
+
+@pytest.mark.parametrize("valor", [-1, 100.01, 150])
+def test_desconto_invalido(valor):
+    with pytest.raises(ValueError):
+        calcula_frete("SP", 1, desconto_pct=valor)
```
