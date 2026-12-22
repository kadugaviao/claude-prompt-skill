**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`. It has no tests yet. Cover a normal file and a missing file.

## Context
- Python >=3.12, pytest>=8 (dev extra), `testpaths = ["tests"]` in `pyproject.toml`; the code uses a src layout (`src/fretes/`).
- `gera_relatorio(caminho)` loads a JSON list of orders with `json.load(open(caminho))`. Any exception during loading returns `{}` (bare `except`). Otherwise it returns `{"qtd", "soma", "media"}`, computed from each order's `"total"` key.
- The only existing test file is `tests/test_frete.py`.

## Inputs
Files to read: `src/fretes/relatorio.py`, `tests/test_frete.py` (to match its import style and conventions).

## Task and scope
1. Create `tests/test_relatorio.py` with at least:
   - a normal case: write a JSON file with a few orders into pytest's `tmp_path` and assert the exact `qtd`, `soma` and `media`;
   - a missing-file case: pass a path under `tmp_path` that doesn't exist and assert the result is `{}`.
2. Out of scope: changing `src/fretes/relatorio.py`, because the request asks only for tests. If you spot behaviour that looks wrong (e.g. an empty list, or a missing `"total"` key), report it instead of testing or fixing it.

## Constraints
- Use only pytest and the standard library, with no new dependencies.
- Create the test files in `tmp_path`, not as fixtures committed to the repo.
- Don't add abstractions, helpers or parametrization the two cases don't need.

## Done when
- `pytest tests/test_relatorio.py` passes, and `pytest` (the full suite) still passes.

## Autonomy
Can do without asking: create `tests/test_relatorio.py`, run pytest. · Ask before: editing any file under `src/`, adding dependencies or changing `pyproject.toml`.
Assumptions (say if any is wrong): confirm: the file name is `tests/test_relatorio.py`; confirm: the import follows whatever `tests/test_frete.py` does (if it fails because the package isn't installed, report that instead of changing the config).
Before assuming anything not listed here, check the code.

## Response format
1. Summary in up to 3 sentences.
2. Files changed, one per line, with the reason.
3. Verification: commands run and their output.
4. Risks and open points (up to 5; omit if none), including any suspicious behaviour you saw in `gera_relatorio`.
```

**O que mudou:**
- Added the function's current behaviour, the pytest setup and the `tmp_path` approach so the tests don't depend on committed fixture files.
- Kept `src/` out of scope. Suspicious behaviour gets reported, not fixed.
- Added a concrete done check: `pytest tests/test_relatorio.py` plus the full suite.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
