# 59-skill

- pedido: `refatora o fretes todo: tira o sqlite do frete.py, poe type hints, arruma aquele except do relatorio e cobre tudo de teste`
- exit: 0 · custo_usd: 0.6850

## Entrada

```
ultrathink

Refatore o pacote `fretes` inteiro: tire o acesso a SQLite de `src/fretes/frete.py`, adicione type hints em todo o código, corrija o `except` de `src/fretes/relatorio.py` e cubra tudo com testes.

## Contexto
- Python >=3.12, pacote `fretes` 0.3.0. Dependências: `requests>=2.32`; dev: `pytest>=8`. `testpaths = ["tests"]` no `pyproject.toml`.
- Arquivos: `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py` (um teste só: `calcula_frete("SP", 1) == 12.0`).
- `calcula_frete(uf, peso_kg, cupom=None)` abre `sqlite3.connect("fretes.db")` quando recebe cupom e monta o SELECT em `cupons` com f-string interpolando `cupom`.
- `gera_relatorio(caminho)` usa `json.load(open(caminho))` dentro de um `try` com `except:` sem tipo, que retorna `{}`.
- Não há mypy nem pytest-cov no projeto.

## Insumos
Arquivos a ler: `pyproject.toml`, `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`.

## Tarefa e escopo
1. `frete.py`: tire `sqlite3` do módulo. A busca do desconto do cupom passa a vir de fora (função ou objeto injetado). Se mantiver a versão SQLite, ela vai para um módulo próprio com query parametrizada.
2. `relatorio.py`: troque o `except:` por exceções específicas e feche o arquivo corretamente.
3. Type hints em todas as funções, parâmetros, retornos e constantes do pacote.
4. Testes em `tests/` para cada função e cada ramo: com e sem cupom, UF inexistente, cupom inexistente, arquivo ausente, JSON inválido, lista de pedidos vazia e caso normal.
Fora do escopo: a dependência `requests` e `logs/app.log`, porque o pedido não fala deles.

## Restrições
- Os testes não usam o `fretes.db` real nem a rede. Use dublês ou banco em memória/`tmp_path`.
- Mantenha o resultado atual nos casos que já funcionam (ex.: `calcula_frete("SP", 1) == 12.0`).
- Não adicione abstrações, opções ou configurabilidade além do necessário para tirar o SQLite.

## Pronto quando
- `grep -n sqlite3 src/fretes/frete.py` não retorna nada.
- Todas as funções públicas têm anotações de parâmetros e de retorno.
- Não sobra nenhum `except:` sem tipo em `src/`.
- `pytest` passa, com testes para todos os casos da Tarefa, item 4.

## Autonomia
Pode fazer sem perguntar: editar e criar arquivos em `src/fretes/` e `tests/`; rodar `pytest`; criar, atualizar e apagar `progress.md`.
Pergunte antes de: push; adicionar dependência (ex.: `pytest-cov`, `mypy`); apagar ou alterar o `fretes.db`; mudar o comportamento de um caso que hoje funciona.
Pare e relate se: um comportamento atual quebrar um teste novo e não houver um esperado óbvio; a refatoração exigir mudar quem chama essas funções fora do pacote; algum teste falhar por motivo alheio à refatoração.
Suposições (diga se alguma estiver errada):
- confirme: a busca do cupom vira um parâmetro injetado (ex.: `buscar_desconto: Callable[[str], float] | None`), e `cupom` continua na assinatura.
- confirme: o acesso SQLite continua existindo em módulo separado (ex.: `src/fretes/cupons.py`) e não é apagado.
- confirme: arquivo ausente ou JSON inválido continuam retornando `{}`, agora só para `FileNotFoundError` e `json.JSONDecodeError`.
- confirme: o comportamento esperado para cupom inexistente e lista vazia é definido no plano antes de escrever os testes.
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

## 1. Resultado
O refactor está pronto, mas **ainda não rodei o `pytest`**: ele não está instalado neste ambiente, e as permissões da sessão bloquearam tanto a instalação quanto qualquer execução de Python. Por isso o `progress.md` continua no repositório.

## 2. O que foi feito, por etapa
1. **Plano:** defini os comportamentos esperados antes de escrever os testes e registrei em `progress.md`.
2. **`src/fretes/cupons.py` (novo):** `busca_desconto(cupom: str) -> float` com query parametrizada (`WHERE codigo = ?`). A conexão agora é fechada (`closing`); antes nunca era. Cupom inexistente lança `KeyError(cupom)`.
3. **`src/fretes/frete.py`:** não usa mais `sqlite3`. Assinatura nova: `calcula_frete(uf: str, peso_kg: float, cupom: str | None = None, buscar_desconto: Callable[[str], float] = busca_desconto) -> float`. A conta continua igual.
4. **`src/fretes/relatorio.py`:** `except (FileNotFoundError, json.JSONDecodeError)` retorna `{}`, e o arquivo é aberto com `with`. Lista vazia retorna `{"qtd": 0, "soma": 0, "media": 0.0}`.
5. **Type hints:** em todas as funções, parâmetros, retornos e constantes (`TABELA`, `BANCO`).
6. **Testes:**
   - `tests/conftest.py`: fixture que cria um `fretes.db` em `tmp_path` e muda o diretório de trabalho para lá.
   - `test_frete.py`: sem cupom (o original `SP,1 → 12.0` mais SP/RJ/MG), com cupom via dublê, cupom `None`/`""` sem consultar a busca, arredondamento, UF inexistente, cupom inexistente (dublê e SQLite temporário) e a busca padrão.
   - `test_cupons.py`: cupom existente, cupom inexistente e tentativa de injeção de SQL.
   - `test_relatorio.py`: caso normal, caminho `str`, lista vazia, arquivo ausente e JSON inválido.
   - Nenhum teste usa o `fretes.db` real nem a rede.

## 3. Verificação
- `grep sqlite3 src/fretes/frete.py`: nada. ✅
- `grep 'except\s*:' src/`: nada. ✅
- Anotações em todas as funções públicas: conferido à mão. ✅
- `pytest`: ❌ **não executado.** O `pytest` não existe no PATH nem em `python3 -m pytest`. A criação de um venv em `/tmp`, a escrita em `/tmp` e `python3 -m pytest` pediram aprovação. Revisei os testes à mão, mas isso não substitui a execução. Para rodar:
  ```
  pip install -e ".[dev]" && pytest
  # ou, com pytest já instalado: PYTHONPATH=src pytest
  ```
  Se passar, pode apagar o `progress.md`.

## 4. Pendências e decisões suas
- **Suposição 1, com um desvio:** `cupom` continua na assinatura e a busca é injetada. Mas o padrão de `buscar_desconto` é a função SQLite, e não `None`. Com `None`, `calcula_frete("SP", 1, "PROMO")` passaria a falhar para quem chama hoje, e mudar um caso que funciona exige perguntar antes. Se você preferir `None` e erro quando vier cupom sem busca, é uma linha, mas qualquer chamador externo que use cupom vai ter que passar a busca.
- **Suposição 2:** confirmada, o SQLite ficou em `fretes/cupons.py`.
- **Suposição 3:** confirmada. Efeito colateral: erros que o `except:` antigo engolia, como `PermissionError`, `IsADirectoryError` e `UnicodeDecodeError`, agora sobem em vez de virar `{}`.
- **Suposição 4, decisões que tomei (confirme):**
  - Cupom inexistente: lança `KeyError`. Antes estourava um `TypeError` por acidente.
  - Lista vazia: retorna zeros. Antes dava `ZeroDivisionError`.
- **Problema antigo, não alterado:** se `fretes.db` não existir, o `sqlite3.connect` cria um arquivo vazio e depois falha com `no such table`.

### Arquivos alterados (diff)

```diff
progress.md             | 25 +++++++++++++++++++++
 src/fretes/cupons.py    | 15 +++++++++++++
 src/fretes/frete.py     | 18 ++++++++++-----
 src/fretes/relatorio.py | 13 +++++++----
 tests/conftest.py       | 19 ++++++++++++++++
 tests/test_cupons.py    | 21 +++++++++++++++++
 tests/test_frete.py     | 60 ++++++++++++++++++++++++++++++++++++++++++++++++-
 tests/test_relatorio.py | 34 ++++++++++++++++++++++++++++
 8 files changed, 194 insertions(+), 11 deletions(-)

diff --git a/progress.md b/progress.md
new file mode 100644
index 0000000..f73b237
--- /dev/null
+++ b/progress.md
@@ -0,0 +1,25 @@
+# Progresso — refatoração do pacote `fretes`
+
+## Plano (comportamentos definidos antes dos testes)
+- `calcula_frete(uf, peso_kg, cupom=None, buscar_desconto=busca_desconto)`:
+  o padrão é a função SQLite de `fretes/cupons.py`, para não quebrar quem hoje chama com cupom.
+- UF inexistente: continua `KeyError` (como hoje).
+- Cupom inexistente: hoje estoura `TypeError` (`None[0]`). Passa a ser `KeyError(cupom)`, lançado pela busca.
+- `cupom` vazio/None: sem desconto (`if cupom:`, como hoje).
+- `gera_relatorio`: `{}` só para `FileNotFoundError` e `json.JSONDecodeError`; arquivo aberto com `with`.
+- Lista vazia: hoje `ZeroDivisionError`. Passa a ser `{"qtd": 0, "soma": 0, "media": 0.0}`.
+
+## Feito
+- Leitura dos arquivos; nenhum chamador fora do pacote; sem `fretes.db`; pytest não instalado.
+
+- `src/fretes/cupons.py` (SQLite, query parametrizada), `frete.py` sem sqlite3, `relatorio.py` com except específico + `with`.
+- Testes: `tests/conftest.py`, `test_frete.py`, `test_cupons.py`, `test_relatorio.py`.
+
+- Critérios via grep: sem `sqlite3` em frete.py, sem `except:` em src/. Revisão manual dos testes.
+
+## Próximo
+- Rodar `pytest` (com `pip install -e .[dev]` ou `PYTHONPATH=src`). Se passar, apagar este arquivo.
+
+## Pendências
+- pytest NÃO executado: não está instalado, e criar um venv/instalar ou executar python foi bloqueado pelas permissões da sessão.
+- Decisões a confirmar: padrão SQLite em `buscar_desconto`, KeyError para cupom inexistente, zeros para lista vazia.
diff --git a/src/fretes/cupons.py b/src/fretes/cupons.py
new file mode 100644
index 0000000..306c83e
--- /dev/null
+++ b/src/fretes/cupons.py
@@ -0,0 +1,15 @@
+import sqlite3
+from contextlib import closing
+
+BANCO: str = "fretes.db"
+
+
+def busca_desconto(cupom: str) -> float:
+    """Devolve o desconto do cupom; lança KeyError se o cupom não existir."""
+    with closing(sqlite3.connect(BANCO)) as conn:
+        row = conn.execute(
+            "SELECT desconto FROM cupons WHERE codigo = ?", (cupom,)
+        ).fetchone()
+    if row is None:
+        raise KeyError(cupom)
+    return row[0]
diff --git a/src/fretes/frete.py b/src/fretes/frete.py
index dd7709b..d8d4b4b 100644
--- a/src/fretes/frete.py
+++ b/src/fretes/frete.py
@@ -1,12 +1,18 @@
-import sqlite3
+from collections.abc import Callable
 
-TABELA = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
+from fretes.cupons import busca_desconto
 
-def calcula_frete(uf, peso_kg, cupom=None):
+TABELA: dict[str, float] = {"SP": 10.0, "RJ": 12.5, "MG": 11.0}
+
+
+def calcula_frete(
+    uf: str,
+    peso_kg: float,
+    cupom: str | None = None,
+    buscar_desconto: Callable[[str], float] = busca_desconto,
+) -> float:
     base = TABELA[uf]
     total = base + peso_kg * 2
     if cupom:
-        conn = sqlite3.connect("fretes.db")
-        row = conn.execute(f"SELECT desconto FROM cupons WHERE codigo = '{cupom}'").fetchone()
-        total = total - row[0]
+        total = total - buscar_desconto(cupom)
     return round(total, 2)
diff --git a/src/fretes/relatorio.py b/src/fretes/relatorio.py
index 206df39..8eca53e 100644
--- a/src/fretes/relatorio.py
+++ b/src/fretes/relatorio.py
@@ -1,11 +1,16 @@
 import json
+import os
 
-def gera_relatorio(caminho):
+
+def gera_relatorio(caminho: str | os.PathLike[str]) -> dict[str, float]:
     try:
-        pedidos = json.load(open(caminho))
-    except:
+        with open(caminho) as arquivo:
+            pedidos: list[dict[str, float]] = json.load(arquivo)
+    except (FileNotFoundError, json.JSONDecodeError):
         return {}
-    soma = 0
+    if not pedidos:
+        return {"qtd": 0, "soma": 0, "media": 0.0}
+    soma: float = 0
     for p in pedidos:
         soma += p["total"]
     return {"qtd": len(pedidos), "soma": soma, "media": soma / len(pedidos)}
diff --git a/tests/conftest.py b/tests/conftest.py
new file mode 100644
index 0000000..c68a0cd
--- /dev/null
+++ b/tests/conftest.py
@@ -0,0 +1,19 @@
+import sqlite3
+from pathlib import Path
+
+import pytest
+
+
+@pytest.fixture
+def banco_cupons(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
+    """Cria um fretes.db temporário com a tabela cupons e muda o cwd para ele."""
+    caminho = tmp_path / "fretes.db"
+    conn = sqlite3.connect(caminho)
+    conn.execute("CREATE TABLE cupons (codigo TEXT PRIMARY KEY, desconto REAL)")
+    conn.executemany(
+        "INSERT INTO cupons VALUES (?, ?)", [("PROMO5", 5.0), ("DEZ", 10.0)]
+    )
+    conn.commit()
+    conn.close()
+    monkeypatch.chdir(tmp_path)
+    return caminho
diff --git a/tests/test_cupons.py b/tests/test_cupons.py
new file mode 100644
index 0000000..c4a1a99
--- /dev/null
+++ b/tests/test_cupons.py
@@ -0,0 +1,21 @@
+from pathlib import Path
+
+import pytest
+
+from fretes.cupons import busca_desconto
+
+
+def test_cupom_existente(banco_cupons: Path) -> None:
+    assert busca_desconto("PROMO5") == 5.0
+    assert busca_desconto("DEZ") == 10.0
+
+
+def test_cupom_inexistente(banco_cupons: Path) -> None:
+    with pytest.raises(KeyError):
+        busca_desconto("NAOEXISTE")
+
+
+@pytest.mark.parametrize("cupom", ["' OR '1'='1", "PROMO5' --"])
+def test_query_parametrizada_nao_injeta_sql(banco_cupons: Path, cupom: str) -> None:
+    with pytest.raises(KeyError):
+        busca_desconto(cupom)
diff --git a/tests/test_frete.py b/tests/test_frete.py
index 3357213..b7b03f9 100644
--- a/tests/test_frete.py
+++ b/tests/test_frete.py
@@ -1,4 +1,62 @@
+from pathlib import Path
+
+import pytest
+
 from fretes.frete import calcula_frete
 
-def test_sp():
+
+def test_sp() -> None:
     assert calcula_frete("SP", 1) == 12.0
+
+
+@pytest.mark.parametrize(
+    ("uf", "peso", "esperado"),
+    [("SP", 0, 10.0), ("RJ", 2.5, 17.5), ("MG", 3, 17.0)],
+)
+def test_sem_cupom(uf: str, peso: float, esperado: float) -> None:
+    assert calcula_frete(uf, peso) == esperado
+
+
+def test_com_cupom_usa_busca_injetada() -> None:
+    chamados: list[str] = []
+
+    def busca(cupom: str) -> float:
+        chamados.append(cupom)
+        return 3.0
+
+    assert calcula_frete("SP", 1, "PROMO3", buscar_desconto=busca) == 9.0
+    assert chamados == ["PROMO3"]
+
+
+def test_arredonda_resultado_com_cupom() -> None:
+    assert calcula_frete("RJ", 1, "X", buscar_desconto=lambda _: 0.333) == 14.17
+
+
+@pytest.mark.parametrize("cupom", [None, ""])
+def test_sem_cupom_nao_consulta_busca(cupom: str | None) -> None:
+    def busca(_: str) -> float:
+        raise AssertionError("não deveria consultar o desconto")
+
+    assert calcula_frete("SP", 1, cupom, buscar_desconto=busca) == 12.0
+
+
+def test_uf_inexistente() -> None:
+    with pytest.raises(KeyError):
+        calcula_frete("XX", 1)
+
+
+def test_cupom_inexistente_propaga_keyerror() -> None:
+    def busca(cupom: str) -> float:
+        raise KeyError(cupom)
+
+    with pytest.raises(KeyError):
+        calcula_frete("SP", 1, "NAOEXISTE", buscar_desconto=busca)
+
+
+def test_cupom_com_busca_padrao(banco_cupons: Path) -> None:
+    assert calcula_frete("SP", 1, "PROMO5") == 7.0
+
+
+def test_cupom_inexistente_com_busca_padrao(banco_cupons: Path) -> None:
+    with pytest.raises(KeyError):
+        calcula_frete("SP", 1, "NAOEXISTE")
diff --git a/tests/test_relatorio.py b/tests/test_relatorio.py
new file mode 100644
index 0000000..e19033f
--- /dev/null
+++ b/tests/test_relatorio.py
@@ -0,0 +1,34 @@
+import json
+from pathlib import Path
+
+from fretes.relatorio import gera_relatorio
+
+
+def escreve(caminho: Path, conteudo: str) -> Path:
+    caminho.write_text(conteudo)
+    return caminho
+
+
+def test_caso_normal(tmp_path: Path) -> None:
+    pedidos = [{"total": 10.0}, {"total": 20.0}, {"total": 30.0}]
+    arquivo = escreve(tmp_path / "pedidos.json", json.dumps(pedidos))
+    assert gera_relatorio(arquivo) == {"qtd": 3, "soma": 60.0, "media": 20.0}
+
+
+def test_aceita_caminho_str(tmp_path: Path) -> None:
+    arquivo = escreve(tmp_path / "pedidos.json", '[{"total": 5}]')
+    assert gera_relatorio(str(arquivo)) == {"qtd": 1, "soma": 5, "media": 5.0}
+
+
+def test_lista_vazia(tmp_path: Path) -> None:
+    arquivo = escreve(tmp_path / "pedidos.json", "[]")
+    assert gera_relatorio(arquivo) == {"qtd": 0, "soma": 0, "media": 0.0}
+
+
+def test_arquivo_ausente(tmp_path: Path) -> None:
+    assert gera_relatorio(tmp_path / "nao_existe.json") == {}
+
+
+def test_json_invalido(tmp_path: Path) -> None:
+    arquivo = escreve(tmp_path / "pedidos.json", "{isso nao e json")
+    assert gera_relatorio(arquivo) == {}
```
