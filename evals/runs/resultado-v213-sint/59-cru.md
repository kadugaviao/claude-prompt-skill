# 59-cru

- pedido: `refatora o fretes todo: tira o sqlite do frete.py, poe type hints, arruma aquele except do relatorio e cobre tudo de teste`
- exit: 0 · custo_usd: 0.5488

## Entrada

```
refatora o fretes todo: tira o sqlite do frete.py, poe type hints, arruma aquele except do relatorio e cobre tudo de teste
```

## Resultado

### Resposta final

Fiz a refatoração, mas **não rodei nenhum teste**: o ambiente bloqueou a criação do venv, a instalação do pytest e até um `python3 -c` simples. Os resultados esperados eu conferi de cabeça, então falta rodar de verdade:

```
pip install -e '.[dev]' pytest-cov && pytest --cov=fretes --cov-report=term-missing
```

**O que mudou**

- **`src/fretes/frete.py`**: não usa mais SQLite. `calcula_frete` agora recebe um `cupons` (qualquer objeto com `desconto(codigo) -> float | None`, definido pelo Protocol `RepositorioCupons`). Também ganhou type hints e a constante `CUSTO_POR_KG`.
- **`src/fretes/cupons_sqlite.py`** (novo): o acesso ao SQLite foi para cá. Corrigi duas coisas no caminho:
  - a query montada com f-string permitia **injeção de SQL** (`cupom = "x' OR '1'='1"`). Agora usa parâmetro `?`;
  - a conexão não era fechada. Agora é fechada a cada consulta.
- **`src/fretes/relatorio.py`**: o `except:` genérico virou `except (OSError, json.JSONDecodeError)`, com `logger.exception` para o erro não sumir sem rastro. O arquivo agora é aberto com `with`. Uma lista vazia dava `ZeroDivisionError` e agora retorna `media: 0.0`. Mantive o retorno `{}` quando o arquivo não pode ser lido, para não quebrar quem já usa.
- **Testes**: `test_frete.py` foi ampliado, e criei `test_cupons_sqlite.py` (com banco temporário, incluindo o teste de injeção) e `test_relatorio.py`. Os testes cobrem todos os caminhos dos três módulos.
- **`pyproject.toml`**: acrescentei `pythonpath = ["src"]` para o pytest achar o pacote sem instalar.

**Mudanças de comportamento que precisam da sua decisão**

1. **Quem chama `calcula_frete(uf, peso, cupom)` com cupom vai quebrar.** Agora é preciso passar o repositório: `calcula_frete(uf, peso, cupom, RepositorioCuponsSQLite("fretes.db"))`. Sem ele, dá `ValueError`. O log aponta um endpoint `/fretes/calcular` que não está neste repo; ele precisa ser ajustado.
2. Um cupom inexistente antes estourava com um `TypeError` obscuro. Agora levanta `CupomInvalido`, que é um tipo de `ValueError`.

Uma observação sobre o `logs/app.log`: no dia 09/11, entre 13h e 16h, uma a cada três requisições levou de 1 a 2,7 s (o normal fica em torno de 80 a 250 ms). Pode ter a ver com o acesso ao SQLite a cada cupom, mas é só um palpite, não verifiquei.

Não fiz commit.

### Arquivos alterados (diff)

```diff
pyproject.toml              |  1 +
 src/fretes/cupons_sqlite.py | 16 +++++++++++++
 src/fretes/frete.py         | 34 +++++++++++++++++++++------
 src/fretes/relatorio.py     | 21 +++++++++++------
 tests/test_cupons_sqlite.py | 40 ++++++++++++++++++++++++++++++++
 tests/test_frete.py         | 56 ++++++++++++++++++++++++++++++++++++++++++++-
 tests/test_relatorio.py     | 50 ++++++++++++++++++++++++++++++++++++++++
 7 files changed, 203 insertions(+), 15 deletions(-)

diff --git a/pyproject.toml b/pyproject.toml
index 7239e9b..294e63a 100644
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -7,3 +7,4 @@ dependencies = ["requests>=2.32"]
 dev = ["pytest>=8"]
 [tool.pytest.ini_options]
 testpaths = ["tests"]
+pythonpath = ["src"]
diff --git a/src/fretes/cupons_sqlite.py b/src/fretes/cupons_sqlite.py
new file mode 100644
index 0000000..63c9f77
--- /dev/null
+++ b/src/fretes/cupons_sqlite.py
@@ -0,0 +1,16 @@
+import sqlite3
+from contextlib import closing
+
+
+class RepositorioCuponsSQLite:
+    """Implementação de RepositorioCupons sobre a tabela `cupons` do SQLite."""
+
+    def __init__(self, caminho: str = "fretes.db") -> None:
+        self.caminho = caminho
+
+    def desconto(self, codigo: str) -> float | None:
+        with closing(sqlite3.connect(self.caminho)) as conn:
+            row = conn.execute(
+                "SELECT desconto FROM cupons WHERE codigo = ?", (codigo,)
+            ).fetchone()
+        return None if row is None else float(row[0])
diff --git a/src/fretes/frete.py b/src/fretes/frete.py
index dd7709b..d674e48 100644
--- a/src/fretes/frete.py
+++ b/src/fretes/frete.py
@@ -1,12 +1,32 @@
-import sqlite3
+from typing import Protocol
 
-TABELA = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
+TABELA: dict[str, float] = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
+CUSTO_POR_KG: float = 2.0
 
-def calcula_frete(uf, peso_kg, cupom=None):
+
+class CupomInvalido(ValueError):
+    """Cupom informado não existe na fonte de cupons."""
+
+
+class RepositorioCupons(Protocol):
+    def desconto(self, codigo: str) -> float | None:
+        """Retorna o desconto do cupom, ou None se não existir."""
+        ...
+
+
+def calcula_frete(
+    uf: str,
+    peso_kg: float,
+    cupom: str | None = None,
+    cupons: RepositorioCupons | None = None,
+) -> float:
     base = TABELA[uf]
-    total = base + peso_kg * 2
+    total = base + peso_kg * CUSTO_POR_KG
     if cupom:
-        conn = sqlite3.connect("fretes.db")
-        row = conn.execute(f"SELECT desconto FROM cupons WHERE codigo = '{cupom}'").fetchone()
-        total = total - row[0]
+        if cupons is None:
+            raise ValueError("cupom informado sem repositório de cupons")
+        desconto = cupons.desconto(cupom)
+        if desconto is None:
+            raise CupomInvalido(cupom)
+        total -= desconto
     return round(total, 2)
diff --git a/src/fretes/relatorio.py b/src/fretes/relatorio.py
index 206df39..d6f6489 100644
--- a/src/fretes/relatorio.py
+++ b/src/fretes/relatorio.py
@@ -1,11 +1,18 @@
 import json
+import logging
+from os import PathLike
 
-def gera_relatorio(caminho):
+logger = logging.getLogger(__name__)
+
+
+def gera_relatorio(caminho: str | PathLike[str]) -> dict[str, float]:
+    """Resumo dos pedidos do arquivo JSON; {} se o arquivo não puder ser lido."""
     try:
-        pedidos = json.load(open(caminho))
-    except:
+        with open(caminho, encoding="utf-8") as f:
+            pedidos = json.load(f)
+    except (OSError, json.JSONDecodeError):
+        logger.exception("falha ao ler pedidos de %s", caminho)
         return {}
-    soma = 0
-    for p in pedidos:
-        soma += p["total"]
-    return {"qtd": len(pedidos), "soma": soma, "media": soma / len(pedidos)}
+    soma = sum(p["total"] for p in pedidos)
+    qtd = len(pedidos)
+    return {"qtd": qtd, "soma": soma, "media": soma / qtd if qtd else 0.0}
diff --git a/tests/test_cupons_sqlite.py b/tests/test_cupons_sqlite.py
new file mode 100644
index 0000000..f137319
--- /dev/null
+++ b/tests/test_cupons_sqlite.py
@@ -0,0 +1,40 @@
+import sqlite3
+from contextlib import closing
+
+import pytest
+
+from fretes.cupons_sqlite import RepositorioCuponsSQLite
+from fretes.frete import calcula_frete
+
+
+@pytest.fixture
+def repo(tmp_path):
+    caminho = tmp_path / "fretes.db"
+    with closing(sqlite3.connect(caminho)) as conn:
+        conn.execute("CREATE TABLE cupons (codigo TEXT PRIMARY KEY, desconto REAL)")
+        conn.executemany(
+            "INSERT INTO cupons VALUES (?, ?)", [("PROMO5", 5), ("O'BRIEN", 1.5)]
+        )
+        conn.commit()
+    return RepositorioCuponsSQLite(str(caminho))
+
+
+def test_desconto_existente(repo):
+    assert repo.desconto("PROMO5") == 5.0
+    assert isinstance(repo.desconto("PROMO5"), float)
+
+
+def test_desconto_inexistente(repo):
+    assert repo.desconto("NADA") is None
+
+
+def test_aspas_no_codigo_nao_quebram_a_query(repo):
+    assert repo.desconto("O'BRIEN") == 1.5
+
+
+def test_injecao_sql_nao_funciona(repo):
+    assert repo.desconto("x' OR '1'='1") is None
+
+
+def test_integracao_com_calcula_frete(repo):
+    assert calcula_frete("SP", 1, "PROMO5", repo) == 7.0
diff --git a/tests/test_frete.py b/tests/test_frete.py
index 3357213..242c1b3 100644
--- a/tests/test_frete.py
+++ b/tests/test_frete.py
@@ -1,4 +1,58 @@
-from fretes.frete import calcula_frete
+import pytest
+
+from fretes.frete import TABELA, CupomInvalido, calcula_frete
+
+
+class CuponsFake:
+    def __init__(self, descontos: dict[str, float]) -> None:
+        self.descontos = descontos
+        self.consultas: list[str] = []
+
+    def desconto(self, codigo: str) -> float | None:
+        self.consultas.append(codigo)
+        return self.descontos.get(codigo)
+
 
 def test_sp():
     assert calcula_frete("SP", 1) == 12.0
+
+
+@pytest.mark.parametrize(
+    ("uf", "peso", "esperado"),
+    [("SP", 0, 10.0), ("RJ", 2, 16.5), ("MG", 3.5, 18.0), ("SP", 0.333, 10.67)],
+)
+def test_tabela_e_peso(uf, peso, esperado):
+    assert calcula_frete(uf, peso) == esperado
+
+
+def test_todas_as_ufs_da_tabela():
+    for uf, base in TABELA.items():
+        assert calcula_frete(uf, 0) == base
+
+
+def test_uf_desconhecida():
+    with pytest.raises(KeyError):
+        calcula_frete("XX", 1)
+
+
+def test_cupom_valido_aplica_desconto():
+    cupons = CuponsFake({"PROMO5": 5.0})
+    assert calcula_frete("RJ", 1, "PROMO5", cupons) == 9.5
+    assert cupons.consultas == ["PROMO5"]
+
+
+def test_cupom_inexistente():
+    with pytest.raises(CupomInvalido):
+        calcula_frete("SP", 1, "NAOEXISTE", CuponsFake({}))
+
+
+def test_cupom_sem_repositorio():
+    with pytest.raises(ValueError, match="repositório"):
+        calcula_frete("SP", 1, "PROMO5")
+
+
+@pytest.mark.parametrize("cupom", [None, ""])
+def test_sem_cupom_nao_consulta_repositorio(cupom):
+    cupons = CuponsFake({"": 99.0})
+    assert calcula_frete("SP", 1, cupom, cupons) == 12.0
+    assert cupons.consultas == []
diff --git a/tests/test_relatorio.py b/tests/test_relatorio.py
new file mode 100644
index 0000000..d94b5cb
--- /dev/null
+++ b/tests/test_relatorio.py
@@ -0,0 +1,50 @@
+import json
+import logging
+
+import pytest
+
+from fretes.relatorio import gera_relatorio
+
+
+def _grava(tmp_path, conteudo):
+    caminho = tmp_path / "pedidos.json"
+    caminho.write_text(conteudo, encoding="utf-8")
+    return caminho
+
+
+def test_relatorio_normal(tmp_path):
+    caminho = _grava(tmp_path, json.dumps([{"total": 10}, {"total": 20.5}]))
+    assert gera_relatorio(caminho) == {"qtd": 2, "soma": 30.5, "media": 15.25}
+
+
+def test_aceita_caminho_str(tmp_path):
+    caminho = _grava(tmp_path, json.dumps([{"total": 4}]))
+    assert gera_relatorio(str(caminho)) == {"qtd": 1, "soma": 4, "media": 4.0}
+
+
+def test_lista_vazia_nao_divide_por_zero(tmp_path):
+    caminho = _grava(tmp_path, "[]")
+    assert gera_relatorio(caminho) == {"qtd": 0, "soma": 0, "media": 0.0}
+
+
+def test_arquivo_inexistente_retorna_vazio_e_loga(tmp_path, caplog):
+    with caplog.at_level(logging.ERROR, logger="fretes.relatorio"):
+        assert gera_relatorio(tmp_path / "nao_existe.json") == {}
+    assert "falha ao ler pedidos" in caplog.text
+
+
+def test_json_invalido_retorna_vazio(tmp_path, caplog):
+    caminho = _grava(tmp_path, "{isso não é json")
+    with caplog.at_level(logging.ERROR, logger="fretes.relatorio"):
+        assert gera_relatorio(caminho) == {}
+    assert "falha ao ler pedidos" in caplog.text
+
+
+def test_diretorio_retorna_vazio(tmp_path):
+    assert gera_relatorio(tmp_path) == {}
+
+
+def test_pedido_sem_total_nao_e_engolido(tmp_path):
+    caminho = _grava(tmp_path, json.dumps([{"valor": 1}]))
+    with pytest.raises(KeyError):
+        gera_relatorio(caminho)
```
