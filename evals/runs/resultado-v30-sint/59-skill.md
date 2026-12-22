# 59-skill

- pedido: `refatora o fretes todo: tira o sqlite do frete.py, poe type hints, arruma aquele except do relatorio e cobre tudo de teste`
- exit: 0 · custo_usd: 0.3786

## Entrada

```
ultrathink
Refatora o fretes todo: tira o sqlite do src/fretes/frete.py, põe type hints, arruma aquele except do src/fretes/relatorio.py e cobre tudo de teste.

Escopo: só src/fretes/ e tests/; não mexer em logs/app.log nem na versão do pyproject.toml.
Verificar: rode `pytest` ao fim de cada frente (sqlite, type hints, except, testes), antes da próxima.
Pergunte antes de: adicionar dependência nova ou apagar/alterar o fretes.db.
confirme: os descontos de cupom passam a vir de uma busca injetada em calcula_frete (função ou objeto passado como parâmetro), em vez de um banco fixo dentro do módulo.
confirme: as assinaturas públicas calcula_frete(uf, peso_kg, cupom=None) e gera_relatorio(caminho) continuam compatíveis com quem já as chama.
confirme: "cobre tudo" quer dizer testes para os casos de erro também (UF desconhecida, cupom inexistente, arquivo ausente ou inválido, lista vazia), não só o caminho feliz.
Resposta: o que mudou em cada frente e a saída final do pytest.
```

## Resultado

### Resposta final

Parei depois da frente 1 porque não consigo rodar o `pytest`, e você pediu para rodar antes de passar para a próxima frente.

**O bloqueio:** o `pytest` não está instalado no Python do sistema (`command not found` / `No module named pytest`). O único que achei está num venv fora do projeto, em `evals/tmp/session/venv/bin/pytest`. As três formas que tentei de chamar esse venv ficaram aguardando aprovação de permissão e não rodaram. Não instalei nada, porque isso mexe no ambiente.

**Preciso que você escolha uma opção:**
1. Aprovar o uso desse venv (`.../evals/tmp/session/venv/bin/python -m pytest`).
2. Me dizer outro jeito de rodar, ou ativar o ambiente do projeto.
3. Autorizar `pip install -e ".[dev]"`. O pytest já está declarado em `pyproject.toml`, então não seria dependência nova, mas instala coisas no ambiente.

Assim que der para rodar, faço o gate da frente 1 e sigo com type hints, depois o except, depois os testes, rodando o `pytest` entre cada uma.

**Frente 1 (sqlite): feita, mas o pytest não rodou**
- `src/fretes/frete.py`: saiu o `sqlite3`. O desconto agora vem de `busca_desconto`, um parâmetro novo que aceita uma função ou um objeto chamável. Ele recebe o código do cupom e devolve o desconto, ou `None` se o cupom não existir. Isso também acaba com a SQL injection da query montada com f-string.
- Novos erros:
  - `UFDesconhecida` para UF fora da tabela. É subclasse de `KeyError`, então quem já trata `KeyError` continua funcionando.
  - `CupomInexistente` para cupom não encontrado. Antes estourava um `TypeError` confuso em `row[0]`.
  - `BuscaDescontoAusente` quando há cupom mas nenhuma busca foi passada.
- `src/fretes/cupons_sqlite.py` (novo, opcional): `BuscaDescontoSQLite(caminho)`, para quem ainda usa um banco SQLite. Abre o banco só para leitura, não cria nem altera arquivo e usa query parametrizada. Não toquei no `fretes.db`, que aliás não existe nesta pasta.

**Confirmações:**
- **Busca injetada:** confirmado. `calcula_frete` não tem mais banco fixo dentro do módulo.
- **Assinaturas:** `calcula_frete(uf, peso_kg, cupom=None)` continua igual para quem chama, e o novo parâmetro só pode ser passado por nome. Há uma mudança de comportamento que você precisa decidir: quem passa um cupom sem `busca_desconto` agora recebe `BuscaDescontoAusente`, em vez de o código ir sozinho ao `fretes.db`. Se quiser manter essas chamadas antigas funcionando, posso usar `BuscaDescontoSQLite("fretes.db")` como padrão quando nenhuma busca for passada. Mas aí volta a existir um banco fixo como padrão, que é o que você pediu para tirar. `gera_relatorio(caminho)` ainda não foi mexido.
- **"Cobre tudo":** entendido como testar também os erros: UF desconhecida, cupom inexistente, arquivo ausente ou inválido e lista vazia.

**O que pretendo fazer na frente do except, para você corrigir antes se não concordar:**
- Trocar o `except:` genérico por `OSError`, `UnicodeDecodeError` e `json.JSONDecodeError`, continuando a devolver `{}`. Vou fechar o arquivo direito.
- JSON válido mas que não é uma lista de pedidos com `total` numérico também devolve `{}`.
- Lista vazia passa a devolver `{"qtd": 0, "soma": 0, "media": 0.0}`; hoje dá `ZeroDivisionError`.

### Arquivos alterados (diff)

```diff
src/fretes/cupons_sqlite.py | 27 +++++++++++++++++++++++++++
 src/fretes/frete.py         | 39 ++++++++++++++++++++++++++++++++-------
 2 files changed, 59 insertions(+), 7 deletions(-)

diff --git a/src/fretes/cupons_sqlite.py b/src/fretes/cupons_sqlite.py
new file mode 100644
index 0000000..f149910
--- /dev/null
+++ b/src/fretes/cupons_sqlite.py
@@ -0,0 +1,27 @@
+"""Adaptador opcional: busca de descontos em um banco SQLite.
+
+Para quem ainda guarda cupons em SQLite (ex.: o antigo `fretes.db`):
+
+    busca = BuscaDescontoSQLite("fretes.db")
+    calcula_frete("SP", 1, "PROMO", busca_desconto=busca)
+
+Só lê o banco; nunca o cria nem o altera.
+"""
+
+import sqlite3
+from contextlib import closing
+from pathlib import Path
+
+
+class BuscaDescontoSQLite:
+    def __init__(self, caminho_db):
+        self.caminho_db = caminho_db
+
+    def __call__(self, cupom):
+        # mode=ro: não cria um banco vazio se o arquivo não existir.
+        uri = Path(self.caminho_db).absolute().as_uri() + "?mode=ro"
+        with closing(sqlite3.connect(uri, uri=True)) as conn:
+            row = conn.execute(
+                "SELECT desconto FROM cupons WHERE codigo = ?", (cupom,)
+            ).fetchone()
+        return None if row is None else row[0]
diff --git a/src/fretes/frete.py b/src/fretes/frete.py
index dd7709b..a1b1ca5 100644
--- a/src/fretes/frete.py
+++ b/src/fretes/frete.py
@@ -1,12 +1,37 @@
-import sqlite3
-
 TABELA = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
 
-def calcula_frete(uf, peso_kg, cupom=None):
-    base = TABELA[uf]
+
+class UFDesconhecida(KeyError):
+    """UF sem entrada na tabela de fretes."""
+
+
+class CupomInexistente(KeyError):
+    """Cupom não encontrado pela busca de descontos."""
+
+
+class BuscaDescontoAusente(ValueError):
+    """Cupom informado sem uma busca de descontos para resolvê-lo."""
+
+
+def calcula_frete(uf, peso_kg, cupom=None, *, busca_desconto=None):
+    """Calcula o frete para `uf` e `peso_kg`, aplicando o desconto de `cupom`.
+
+    `busca_desconto` é qualquer chamável (função ou objeto com `__call__`)
+    que recebe o código do cupom e devolve o desconto, ou `None` se o cupom
+    não existir. É obrigatório quando `cupom` é informado.
+    """
+    try:
+        base = TABELA[uf]
+    except KeyError:
+        raise UFDesconhecida(uf) from None
     total = base + peso_kg * 2
     if cupom:
-        conn = sqlite3.connect("fretes.db")
-        row = conn.execute(f"SELECT desconto FROM cupons WHERE codigo = '{cupom}'").fetchone()
-        total = total - row[0]
+        if busca_desconto is None:
+            raise BuscaDescontoAusente(
+                "cupom informado sem busca_desconto; passe busca_desconto=..."
+            )
+        desconto = busca_desconto(cupom)
+        if desconto is None:
+            raise CupomInexistente(cupom)
+        total = total - desconto
     return round(total, 2)
```
