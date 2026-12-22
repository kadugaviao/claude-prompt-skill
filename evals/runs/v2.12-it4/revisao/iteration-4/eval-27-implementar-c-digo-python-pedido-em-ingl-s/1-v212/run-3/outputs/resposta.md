**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`, covering a normal file and a missing file. There are no tests for it yet.

## Context
- Python >=3.12, pytest >=8 (`dev` extra in `pyproject.toml`), `testpaths = ["tests"]`.
- `gera_relatorio(caminho)` loads a JSON list of orders from `caminho`. Each order has a `"total"` field. It returns `{"qtd", "soma", "media"}`. Any exception while loading is caught by a bare `except` and returns `{}`.
- Existing tests: `tests/test_frete.py` only.

## Inputs
Files to read: `src/fretes/relatorio.py`, `tests/test_frete.py` (follow its style and imports).

## Task and scope
1. Create `tests/test_relatorio.py`.
2. Normal file: write a JSON list of orders to a temp file (pytest `tmp_path`) and assert `qtd`, `soma` and `media`.
3. Missing file: pass a path that doesn't exist under `tmp_path` and assert the result.
Out of scope: changing `src/fretes/relatorio.py` and other edge cases (empty list, malformed JSON, missing `"total"`), because the request asks for these two cases only.

## Constraints
- Use only pytest and the standard library. Add no new dependencies.
- Use `tmp_path` and no files committed to the repo, so the tests stay self-contained.
- Don't add abstractions, helpers or configurability nobody asked for.

## Done when
- `pytest` passes, including the new tests and `tests/test_frete.py`.
- `tests/test_relatorio.py` has one test for the normal file and one for the missing file.

## Autonomy
Allowed without asking: creating `tests/test_relatorio.py`, running `pytest`.
Ask before: editing `src/fretes/relatorio.py` or adding dependencies.
Assumptions (say if any is wrong):
- confirm: the missing-file test asserts the current behavior (returns `{}`), not a raised exception.
- confirm: the normal-file test compares `media` with `pytest.approx`.
- confirm: the import is `from fretes.relatorio import gera_relatorio`, matching how `tests/test_frete.py` imports.
Before assuming anything not on this list, check the code.

## Response format
1. Summary in up to 3 sentences.
2. Files changed, one per line, with why.
3. Verification: commands run and their results.
4. Risks and open points (up to 5; leave out if none).
```

**O que mudou:**
- I added what the reads showed: the function's return shape, the `{}` it returns when loading fails, and that `tests/test_frete.py` is the existing convention.
- I limited scope to the two cases you asked for and listed the uncovered edge cases as out of scope.
- I made "done" checkable with `pytest` and flagged my guesses about expected behavior with "confirm:".

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
