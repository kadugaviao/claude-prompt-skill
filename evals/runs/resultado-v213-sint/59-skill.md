# 59-skill

- pedido: `refatora o fretes todo: tira o sqlite do frete.py, poe type hints, arruma aquele except do relatorio e cobre tudo de teste`
- exit: 0 · custo_usd: 0.8456

## Entrada

```
ultrathink

Refatore o pacote `fretes` inteiro: tire o acesso a sqlite de `src/fretes/frete.py`, ponha type hints em todo o código, arrume o `except` de `src/fretes/relatorio.py` e cubra tudo com testes.

## Contexto
- Python `>=3.12` (`pyproject.toml`), pacote `fretes` 0.3.0 em layout `src/`; única dependência de runtime: `requests>=2.32`; dev: `pytest>=8`, com `testpaths = ["tests"]`.
- O `pyproject.toml` não tem `[build-system]` nem `pythonpath` no pytest; os testes importam `from fretes.frete import calcula_frete`.
- `frete.py`: `calcula_frete(uf, peso_kg, cupom=None)` usa o dict `TABELA` (SP, RJ, MG) e, quando há cupom, abre `sqlite3.connect("fretes.db")` e consulta `cupons` com SQL montado por f-string a partir de `cupom`.
- `relatorio.py`: `gera_relatorio(caminho)` faz `json.load(open(caminho))` dentro de um `try` com `except:` nu que devolve `{}`, e calcula `qtd`, `soma` e `media`.
- `tests/test_frete.py` tem um único teste (`test_sp`).

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`, `pyproject.toml`.

## Tarefa e escopo
1. Rode os testes como estão e registre como o projeto os executa (instalação editável ou `PYTHONPATH=src`).
2. Tire do `frete.py` o acesso a sqlite, mantendo o desconto por cupom funcionando através de uma dependência que o chamador fornece.
3. Arrume o `except` de `relatorio.py` para tratar só as falhas esperadas, sem engolir outros erros.
4. Ponha type hints em todas as funções e constantes públicas.
5. Escreva testes para cada função e cada ramo, incluindo os casos de borda que você encontrar no código.
Fora do escopo: mudar a fórmula do frete, os valores de `TABELA` ou o formato do dict do relatório, porque o pedido é refatoração.

## Restrições
- Não adicione abstrações, opções ou configurabilidade que o pedido não traz.
- Sintaxe de tipos do 3.12 (`X | None`, `list[...]`), porque é o mínimo do projeto.

## Pronto quando
- `pytest` passa, com ao menos um teste por ramo de `calcula_frete` e `gera_relatorio`.
- `frete.py` não importa `sqlite3`.
- `relatorio.py` não tem `except:` nu nem `except Exception` genérico.
- Os testes não dependem de um `fretes.db` real nem de rede.

## Autonomia
Pode fazer sem perguntar: editar arquivos em `src/` e `tests/`; criar módulos novos dentro de `src/fretes/`; criar, atualizar e apagar `progress.md`.
Pergunte antes de: adicionar dependência (inclusive `pytest-cov` ou `mypy`); apagar ou alterar `fretes.db` ou `logs/`; push.
Pare e relate se: os testes não rodarem por causa da configuração do pacote; algum outro código usar `calcula_frete`, `gera_relatorio` ou `fretes.db` de um jeito que a refatoração quebre; uma etapa exigir mudar o comportamento descrito em Fora do escopo.
Suposições (diga se alguma estiver errada):
- confirme: "tirar o sqlite" é mover o lookup de cupom para fora de `frete.py` (um módulo à parte ou injetado), não remover o suporte a cupom.
- confirme: arquivo ausente ou JSON inválido continua devolvendo `{}`; os demais erros propagam.
- confirme: o comportamento para UF fora de `TABELA`, cupom inexistente e lista de pedidos vazia pode ser definido por você, desde que seja explícito e testado; relate o que escolheu.
- confirme: "cobre tudo" significa testar todos os ramos com `pytest`, sem medir cobertura com ferramenta nova.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (feito, próximo passo, pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa.
3. Verificação: comandos e resultados.
4. Pendências e decisões que precisam do usuário.
```

## Resultado

### Resposta final

**1. Resultado:** A refatoração e os testes estão escritos, mas nenhum teste rodou ainda. O pytest não está instalado, e as tentativas de rodar Python precisavam da sua aprovação e não foram executadas.

**2. O que foi feito, por etapa**

- **Etapa 1 (rodar os testes):** `python3 -m pytest` falha com `No module named pytest`. O pacote também não está configurado para os testes acharem o `fretes` sozinhos: não tem `[build-system]`, nem `pythonpath` no pytest, nem `__init__.py`. Só funciona com `PYTHONPATH=src` ou com instalação editável. Tentei `uv run --with 'pytest>=8'` e `python3 -c`, e os dois precisavam de aprovação. No repositório, nenhum outro código usa `calcula_frete`, `gera_relatorio` ou `fretes.db`.
- **Etapa 2 (sqlite fora de `frete.py`):** `calcula_frete(uf, peso_kg, cupom=None, busca_desconto=None)`. O chamador passa uma função que recebe o código do cupom e devolve o desconto, ou `None` se o cupom não existir. A consulta ao sqlite foi para o novo `src/fretes/cupons.py` (`busca_desconto_sqlite`). A query agora usa parâmetro em vez de f-string, o que fecha a injeção de SQL, e a conexão passa a ser fechada.
- **Etapa 3 (`except`):** `relatorio.py` só captura `FileNotFoundError`, `json.JSONDecodeError` e `UnicodeDecodeError` (um arquivo que nem é texto válido conta como JSON inválido). O arquivo agora é aberto com `with`. Qualquer outro erro, como um diretório no lugar do arquivo ou um pedido sem `"total"`, propaga.
- **Etapa 4:** type hints em todas as funções e em `TABELA`, com a sintaxe do 3.12.
- **Etapa 5:** 24 testes em `tests/test_frete.py`, `tests/test_cupons.py` e `tests/test_relatorio.py`, com pelo menos um por ramo. Os bancos dos testes ficam em `tmp_path`, então nada depende de `fretes.db` real nem de rede.

**3. Verificação**
- Feito: uma busca em `src/` mostra que `frete.py` não importa `sqlite3` (só `cupons.py` importa) e que não sobrou nenhum `except:` nu nem `except Exception`.
- **Não feito:** `pytest`. Para rodar sem mexer no projeto: `uv run --no-project --with 'pytest>=8' env PYTHONPATH=src python -m pytest -q`. Mantive o `progress.md`; apague-o depois que os testes passarem.

**4. Pendências e decisões para você**
- **Aprovar a execução do pytest** (comando acima).
- **Mudança que pode quebrar código de fora:** quem chamava `calcula_frete(uf, peso, cupom)` sem a nova função agora recebe `ValueError`. O `logs/app.log` registra chamadas a um serviço `GET /fretes/calcular` cujo código não está neste repositório, então não consegui verificar se ele passa cupom. Se passar, ele precisa enviar `busca_desconto=busca_desconto_sqlite`.
- **Comportamentos que escolhi** (cada um tem teste):
  - UF fora de `TABELA` continua levantando `KeyError`, como antes.
  - Cupom inexistente levanta `ValueError`. Antes dava um `TypeError` por acidente.
  - Cupom vazio (`""`) é tratado como sem cupom.
  - Lista de pedidos vazia devolve `{"qtd": 0, "soma": 0, "media": 0.0}`. Antes dava `ZeroDivisionError`.
- **Pontos que deixei como estão, por ficarem fora do escopo:**
  - Um desconto maior que o frete dá valor negativo. Um teste registra esse comportamento.
  - `sqlite3.connect` cria um `fretes.db` vazio se o arquivo não existir.
  - Um JSON válido que não é uma lista (`null`, ou um objeto com campos) não é validado.
- **Sugestão (está em `pyproject.toml`, que não editei):** acrescentar `pythonpath = ["src"]` em `[tool.pytest.ini_options]` para o `pytest` funcionar sem `PYTHONPATH` nem instalação.
- **Suas suposições:** as quatro estão certas como você descreveu. O cupom continua funcionando, agora por uma função que o chamador passa. Arquivo ausente ou JSON inválido devolvem `{}`. Defini os casos de borda acima. Não usei ferramenta de cobertura.

### Arquivos alterados (diff)

```diff
progress.md             | 15 +++++++++++
 src/fretes/cupons.py    | 11 ++++++++
 src/fretes/frete.py     | 29 ++++++++++++++++-----
 src/fretes/relatorio.py | 19 +++++++++++---
 tests/test_cupons.py    | 40 +++++++++++++++++++++++++++++
 tests/test_frete.py     | 67 +++++++++++++++++++++++++++++++++++++++++++++++--
 tests/test_relatorio.py | 61 ++++++++++++++++++++++++++++++++++++++++++++
 7 files changed, 230 insertions(+), 12 deletions(-)

diff --git a/progress.md b/progress.md
new file mode 100644
index 0000000..c9fbf7e
--- /dev/null
+++ b/progress.md
@@ -0,0 +1,15 @@
+# Progresso — refatoração do pacote `fretes`
+
+## Feito
+- Etapa 1: `python3 -m pytest` → `No module named pytest`. `uv run --with pytest` e `python3 -c` precisam de aprovação e não rodaram.
+  Sem `[build-system]`, sem `pythonpath` no pytest, sem `__init__.py`: os testes só importam `fretes` com `PYTHONPATH=src` ou com instalação editável.
+- Etapa 2: `frete.py` sem sqlite; `calcula_frete(..., busca_desconto=...)`; lookup sqlite em `src/fretes/cupons.py` (query parametrizada, conexão fechada).
+- Etapa 3: `relatorio.py` captura só `FileNotFoundError`, `json.JSONDecodeError` e `UnicodeDecodeError`.
+- Etapa 4: type hints em todas as funções e em `TABELA`.
+- Etapa 5: testes em `tests/test_frete.py`, `tests/test_cupons.py` e `tests/test_relatorio.py`.
+
+## Próximo passo
+- Rodar: `uv run --no-project --with 'pytest>=8' env PYTHONPATH=src python -m pytest -q` (precisa de aprovação).
+
+## Pendências
+- Os testes ainda não rodaram. Apagar este arquivo depois que passarem.
diff --git a/src/fretes/cupons.py b/src/fretes/cupons.py
new file mode 100644
index 0000000..29cc683
--- /dev/null
+++ b/src/fretes/cupons.py
@@ -0,0 +1,11 @@
+import sqlite3
+from contextlib import closing
+
+
+def busca_desconto_sqlite(cupom: str, caminho_db: str = "fretes.db") -> float | None:
+    """Devolve o desconto de `cupom` na tabela `cupons`, ou `None` se ele não existir."""
+    with closing(sqlite3.connect(caminho_db)) as conn:
+        row = conn.execute(
+            "SELECT desconto FROM cupons WHERE codigo = ?", (cupom,)
+        ).fetchone()
+    return None if row is None else row[0]
diff --git a/src/fretes/frete.py b/src/fretes/frete.py
index dd7709b..ee6206b 100644
--- a/src/fretes/frete.py
+++ b/src/fretes/frete.py
@@ -1,12 +1,29 @@
-import sqlite3
+from collections.abc import Callable
 
-TABELA = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
+TABELA: dict[str, float] = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
 
-def calcula_frete(uf, peso_kg, cupom=None):
+
+def calcula_frete(
+    uf: str,
+    peso_kg: float,
+    cupom: str | None = None,
+    busca_desconto: Callable[[str], float | None] | None = None,
+) -> float:
+    """Calcula o frete para `uf` e `peso_kg`, aplicando o desconto de `cupom`.
+
+    `busca_desconto` recebe o código do cupom e devolve o desconto, ou `None`
+    se o cupom não existir. É obrigatória quando há cupom.
+
+    Levanta `KeyError` se `uf` não estiver em `TABELA` e `ValueError` se houver
+    cupom sem `busca_desconto` ou se o cupom não existir.
+    """
     base = TABELA[uf]
     total = base + peso_kg * 2
     if cupom:
-        conn = sqlite3.connect("fretes.db")
-        row = conn.execute(f"SELECT desconto FROM cupons WHERE codigo = '{cupom}'").fetchone()
-        total = total - row[0]
+        if busca_desconto is None:
+            raise ValueError("cupom informado sem busca_desconto")
+        desconto = busca_desconto(cupom)
+        if desconto is None:
+            raise ValueError(f"cupom inexistente: {cupom!r}")
+        total = total - desconto
     return round(total, 2)
diff --git a/src/fretes/relatorio.py b/src/fretes/relatorio.py
index 206df39..7ff9f59 100644
--- a/src/fretes/relatorio.py
+++ b/src/fretes/relatorio.py
@@ -1,11 +1,22 @@
 import json
+import os
 
-def gera_relatorio(caminho):
+
+def gera_relatorio(caminho: str | os.PathLike[str]) -> dict[str, float]:
+    """Resume os pedidos do JSON em `caminho` em `qtd`, `soma` e `media`.
+
+    Devolve `{}` se o arquivo não existir ou não for JSON válido; os demais
+    erros propagam. Uma lista vazia gera `qtd`, `soma` e `media` iguais a zero.
+    """
     try:
-        pedidos = json.load(open(caminho))
-    except:
+        with open(caminho) as arquivo:
+            pedidos = json.load(arquivo)
+    except (FileNotFoundError, json.JSONDecodeError, UnicodeDecodeError):
         return {}
+    qtd = len(pedidos)
+    if qtd == 0:
+        return {"qtd": 0, "soma": 0, "media": 0.0}
     soma = 0
     for p in pedidos:
         soma += p["total"]
-    return {"qtd": len(pedidos), "soma": soma, "media": soma / len(pedidos)}
+    return {"qtd": qtd, "soma": soma, "media": soma / qtd}
diff --git a/tests/test_cupons.py b/tests/test_cupons.py
new file mode 100644
index 0000000..ba3894a
--- /dev/null
+++ b/tests/test_cupons.py
@@ -0,0 +1,40 @@
+import sqlite3
+from contextlib import closing
+from pathlib import Path
+
+import pytest
+
+from fretes.cupons import busca_desconto_sqlite
+from fretes.frete import calcula_frete
+
+
+@pytest.fixture
+def caminho_db(tmp_path: Path) -> str:
+    caminho = str(tmp_path / "cupons.db")
+    with closing(sqlite3.connect(caminho)) as conn:
+        conn.execute("CREATE TABLE cupons (codigo TEXT, desconto REAL)")
+        conn.executemany(
+            "INSERT INTO cupons VALUES (?, ?)", [("PROMO5", 5.0), ("PROMO2", 2.5)]
+        )
+        conn.commit()
+    return caminho
+
+
+def test_devolve_desconto_do_cupom(caminho_db: str) -> None:
+    assert busca_desconto_sqlite("PROMO2", caminho_db) == 2.5
+
+
+def test_cupom_inexistente_devolve_none(caminho_db: str) -> None:
+    assert busca_desconto_sqlite("NAOEXISTE", caminho_db) is None
+
+
+def test_codigo_com_aspas_nao_injeta_sql(caminho_db: str) -> None:
+    # Com o SQL antigo montado por f-string, isto casava com qualquer cupom.
+    assert busca_desconto_sqlite("x' OR '1'='1", caminho_db) is None
+
+
+def test_integra_com_calcula_frete(caminho_db: str) -> None:
+    def busca(cupom: str) -> float | None:
+        return busca_desconto_sqlite(cupom, caminho_db)
+
+    assert calcula_frete("SP", 1, "PROMO5", busca) == 7.0
diff --git a/tests/test_frete.py b/tests/test_frete.py
index 3357213..3a42a69 100644
--- a/tests/test_frete.py
+++ b/tests/test_frete.py
@@ -1,4 +1,67 @@
-from fretes.frete import calcula_frete
+import pytest
 
-def test_sp():
+from fretes.frete import TABELA, calcula_frete
+
+
+def nao_deve_ser_chamada(cupom: str) -> float | None:
+    raise AssertionError(f"busca_desconto chamada com {cupom!r}")
+
+
+def test_sp() -> None:
     assert calcula_frete("SP", 1) == 12.0
+
+
+@pytest.mark.parametrize(
+    ("uf", "peso_kg", "esperado"),
+    [("SP", 1, 12.0), ("RJ", 2, 16.5), ("MG", 0, 11.0)],
+)
+def test_cada_uf_da_tabela(uf: str, peso_kg: float, esperado: float) -> None:
+    assert calcula_frete(uf, peso_kg) == esperado
+
+
+def test_tabela_cobre_so_sp_rj_mg() -> None:
+    assert TABELA == {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
+
+
+def test_arredonda_para_duas_casas() -> None:
+    # 10.0 + 0.333 * 2 = 10.666
+    assert calcula_frete("SP", 0.333) == 10.67
+
+
+def test_uf_fora_da_tabela_levanta_keyerror() -> None:
+    with pytest.raises(KeyError):
+        calcula_frete("BA", 1)
+
+
+def test_cupom_aplica_desconto_da_busca() -> None:
+    chamadas: list[str] = []
+
+    def busca(cupom: str) -> float | None:
+        chamadas.append(cupom)
+        return 5.0
+
+    assert calcula_frete("SP", 1, "PROMO5", busca) == 7.0
+    assert chamadas == ["PROMO5"]
+
+
+def test_sem_cupom_nao_consulta_desconto() -> None:
+    assert calcula_frete("SP", 1, busca_desconto=nao_deve_ser_chamada) == 12.0
+
+
+def test_cupom_vazio_e_tratado_como_sem_cupom() -> None:
+    assert calcula_frete("SP", 1, "", nao_deve_ser_chamada) == 12.0
+
+
+def test_cupom_inexistente_levanta_valueerror() -> None:
+    with pytest.raises(ValueError, match="cupom inexistente"):
+        calcula_frete("SP", 1, "NAOEXISTE", {"PROMO5": 5.0}.get)
+
+
+def test_cupom_sem_busca_desconto_levanta_valueerror() -> None:
+    with pytest.raises(ValueError, match="sem busca_desconto"):
+        calcula_frete("SP", 1, "PROMO5")
+
+
+def test_desconto_maior_que_o_frete_da_valor_negativo() -> None:
+    # Documenta o comportamento atual (fórmula fora do escopo da refatoração).
+    assert calcula_frete("SP", 1, "GRANDE", {"GRANDE": 20.0}.get) == -8.0
diff --git a/tests/test_relatorio.py b/tests/test_relatorio.py
new file mode 100644
index 0000000..c76bfa0
--- /dev/null
+++ b/tests/test_relatorio.py
@@ -0,0 +1,61 @@
+import json
+from pathlib import Path
+
+import pytest
+
+from fretes.relatorio import gera_relatorio
+
+
+def escreve_json(tmp_path: Path, dados: object) -> Path:
+    caminho = tmp_path / "pedidos.json"
+    caminho.write_text(json.dumps(dados), encoding="utf-8")
+    return caminho
+
+
+def test_resume_pedidos(tmp_path: Path) -> None:
+    caminho = escreve_json(tmp_path, [{"total": 10}, {"total": 20.5}])
+    assert gera_relatorio(caminho) == {"qtd": 2, "soma": 30.5, "media": 15.25}
+
+
+def test_aceita_caminho_em_str(tmp_path: Path) -> None:
+    caminho = escreve_json(tmp_path, [{"total": 4}])
+    assert gera_relatorio(str(caminho)) == {"qtd": 1, "soma": 4, "media": 4.0}
+
+
+def test_lista_vazia_devolve_zeros(tmp_path: Path) -> None:
+    caminho = escreve_json(tmp_path, [])
+    assert gera_relatorio(caminho) == {"qtd": 0, "soma": 0, "media": 0.0}
+
+
+def test_arquivo_ausente_devolve_vazio(tmp_path: Path) -> None:
+    assert gera_relatorio(tmp_path / "nao_existe.json") == {}
+
+
+def test_json_invalido_devolve_vazio(tmp_path: Path) -> None:
+    caminho = tmp_path / "pedidos.json"
+    caminho.write_text("[{'total': 1}", encoding="utf-8")
+    assert gera_relatorio(caminho) == {}
+
+
+def test_arquivo_vazio_devolve_vazio(tmp_path: Path) -> None:
+    caminho = tmp_path / "pedidos.json"
+    caminho.write_text("", encoding="utf-8")
+    assert gera_relatorio(caminho) == {}
+
+
+def test_bytes_que_nao_sao_texto_devolvem_vazio(tmp_path: Path) -> None:
+    caminho = tmp_path / "pedidos.json"
+    caminho.write_bytes(b"\xff\xfe\xfa")
+    assert gera_relatorio(caminho) == {}
+
+
+def test_diretorio_propaga_erro(tmp_path: Path) -> None:
+    # Antes o `except:` nu engolia isto e devolvia {}.
+    with pytest.raises(IsADirectoryError):
+        gera_relatorio(tmp_path)
+
+
+def test_pedido_sem_total_propaga_keyerror(tmp_path: Path) -> None:
+    caminho = escreve_json(tmp_path, [{"total": 1}, {"valor": 2}])
+    with pytest.raises(KeyError):
+        gera_relatorio(caminho)
```
