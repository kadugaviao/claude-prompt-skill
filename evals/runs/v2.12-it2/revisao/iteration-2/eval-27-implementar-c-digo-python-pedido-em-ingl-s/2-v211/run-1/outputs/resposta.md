**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`, covering a normal file and a missing file.

## Context
- `gera_relatorio(caminho)` reads a JSON list of orders from `caminho`. On any exception it returns `{}`. Otherwise it returns `{"qtd", "soma", "media"}` computed from each order's `"total"`.
- There are no tests for it yet. The only existing test file is `tests/test_frete.py`.
- pytest>=8 is a dev dependency (`pyproject.toml`, `testpaths = ["tests"]`), Python >=3.12, src layout.

## Inputs
Files to read: `src/fretes/relatorio.py`, `tests/test_frete.py` (follow its import style and conventions), `pyproject.toml`.

## Task and scope
1. Create `tests/test_relatorio.py`.
2. Normal file: write a JSON list of orders with known `"total"` values to a temp file (pytest `tmp_path`), call `gera_relatorio`, and assert `qtd`, `soma` and `media`.
3. Missing file: call it with a path that does not exist inside `tmp_path` and assert the result.
Out of scope: changes to `src/fretes/relatorio.py`, because the request asks only for tests. Cases other than these two (empty list, invalid JSON, orders without `"total"`) are also out of scope.

## Constraints
- Tests assert the function's current behavior. Do not change the code under test to make a test pass.
- Use only pytest and the standard library. Add no new dependencies.
- Do not add fixtures, helpers or parametrization beyond what these two cases need.

## Done when
- `pytest tests/test_relatorio.py` passes with both tests.
- `pytest` (the whole suite) still passes.

## Autonomy
Can do without asking: create `tests/test_relatorio.py`, run pytest. · Ask before: editing `src/fretes/relatorio.py` or any existing file.
Assumptions: confirm: "missing file" means a path that does not exist, not an empty file; confirm: use exact float comparison for `media`, or `pytest.approx` if the values are not exact. Tell me if either is wrong.
Before assuming anything not listed here, check the code.

## Response format
1. Summary in up to 3 sentences.
2. Files changed, one per line, with the reason.
3. Verification: commands run and their results.
4. Risks and open items, up to 5. Include any behavior you saw in `gera_relatorio` that looks wrong, without fixing it. Omit if there are none.
```

**O que mudou:**
- Added what the function does today, the pytest setup, and a pointer to `tests/test_frete.py` so the tests follow its import style.
- Limited the scope to these two tests and said the source file must not change. Other edge cases are listed as out of scope, and anything odd gets reported instead of fixed.
- Added clear done criteria: `pytest tests/test_relatorio.py` and the full `pytest` run must pass.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
