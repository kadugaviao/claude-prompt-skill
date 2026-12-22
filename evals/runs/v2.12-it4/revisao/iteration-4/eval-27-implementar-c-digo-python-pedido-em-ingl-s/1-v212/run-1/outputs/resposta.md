**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`. It has no tests yet. Cover a normal file and a missing file.

## Context
- `gera_relatorio(caminho)` loads a JSON list of orders from `caminho`, sums each order's `"total"`, and returns `{"qtd", "soma", "media"}`. If loading fails for any reason (bare `except:`), it returns `{}`.
- Python >=3.12, pytest>=8 (dev extra). `testpaths = ["tests"]` in `pyproject.toml`.
- The only existing test file is `tests/test_frete.py`.

## Inputs
Files to read: `src/fretes/relatorio.py`, `tests/test_frete.py` (follow its import style and conventions), `pyproject.toml`.

## Task and scope
Create `tests/test_relatorio.py` with at least:
1. Normal file: write a small JSON list of orders with known `"total"` values to a temp file (pytest `tmp_path`), then assert the exact `qtd`, `soma` and `media`.
2. Missing file: call it with a path inside `tmp_path` that doesn't exist and assert it returns `{}`.
Out of scope: changing `src/fretes/relatorio.py` or `tests/test_frete.py`. The task is only to add tests.

## Restrictions
- Don't add fixtures files to the repo or new dependencies. Use `tmp_path` so tests don't depend on the working directory.
- Don't add abstractions, helpers or parametrization beyond what these cases need.

## Done when
- `pytest tests/test_relatorio.py` passes.
- `pytest` (full suite) passes, with no regressions in `tests/test_frete.py`.

## Autonomy
Can do without asking: create `tests/test_relatorio.py`, run pytest.
Ask before: changing any file under `src/`, adding dependencies.
Assumptions: confirm: the missing-file test asserts the current behavior (`{}`), not a raised exception. confirm: other edge cases (empty list, malformed JSON, order without `"total"`) are out of scope. If you notice behavior that looks like a bug while writing tests, report it instead of fixing it or writing a test that locks it in. Tell me if any of these is wrong.
Before assuming anything not listed here, check the code.

## Response format
1. Summary in up to 3 sentences.
2. Files changed, one per line, with why.
3. Verification: commands run and their results.
4. Risks and open points (up to 5; omit if none).
```

**O que mudou:**
- Added the facts from the code: what the function returns, that the bare `except` gives `{}` on any failure, and the pytest setup.
- Named the test file, the `tmp_path` approach and the pytest commands that show it's done.
- Put the "assert `{}` on a missing file" choice and the edge cases left out under Assumptions for you to confirm.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
