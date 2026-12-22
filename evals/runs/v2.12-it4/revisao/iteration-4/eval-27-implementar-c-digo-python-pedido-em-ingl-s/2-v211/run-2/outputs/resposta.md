**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`. It has no tests yet. Cover two cases: a normal file and a missing file.

## Context
- Python >=3.12 with pytest>=8 (the `dev` extra in `pyproject.toml`). `testpaths = ["tests"]`.
- `gera_relatorio(caminho)` opens a JSON file with a list of orders. Each order has a `"total"` key. The function returns a dict with `qtd`, `soma` and `media`. If loading fails, it returns `{}`.
- The only test file today is `tests/test_frete.py`. It uses plain pytest functions and imports with `from fretes.frete import calcula_frete`.

## Inputs
Files to read: `src/fretes/relatorio.py`, `tests/test_frete.py`, `pyproject.toml`.

## Task and scope
1. Create `tests/test_relatorio.py` with plain pytest test functions, following the style of `tests/test_frete.py`.
2. Normal file: write a small JSON list of orders to `tmp_path`. Assert the exact `qtd`, `soma` and `media` values.
3. Missing file: pass a path inside `tmp_path` that doesn't exist. Assert the result is `{}`.
Out of scope: changing `src/fretes/relatorio.py`, and adding tests for other cases (empty list, malformed JSON, missing `"total"`). The request covers only these two cases.

## Constraints
- Create test data inside the test with `tmp_path`. Don't add fixture files to the repo.
- Don't add abstractions, helpers, conftest fixtures or dependencies that weren't asked for.

## Done when
- `pytest tests/test_relatorio.py -v` shows both new tests passing.
- `pytest` passes the whole suite with no new failures.

## Autonomy
Can do without asking: create `tests/test_relatorio.py` and run pytest. · Ask before: changing any file under `src/`, or adding a dependency or pytest config.
Assumptions (say if any is wrong):
- confirm: the tests should pin the current behavior, where a missing file returns `{}`.
- confirm: the `fretes` package can be imported in tests the same way `tests/test_frete.py` does it (for example, it's installed in editable mode). If it can't, report how imports resolve. Don't change `pyproject.toml`.
Before assuming anything beyond this list, check the code.

## Response format
1. Summary in up to 3 sentences.
2. Files changed, one per line, with why.
3. Verification: commands run and their output.
4. Risks and open items (up to 5; omit if none).
```

**O que mudou:**
- I defined what each case asserts: exact `qtd`/`soma`/`media` for the normal file and `{}` for the missing one, based on the current code.
- I set `tmp_path` for test data and `pytest tests/test_relatorio.py -v` as the check.
- I left changes to `relatorio.py` and extra edge cases out of scope.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
