**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`, which has no tests yet. Cover a normal file and a missing file.

## Context
- Python >=3.12, pytest>=8 (in the `dev` extra), `testpaths = ["tests"]` in `pyproject.toml`.
- `gera_relatorio(caminho)` loads a JSON list of orders from `caminho`, each with a `"total"` key, and returns `{"qtd", "soma", "media"}`. If loading fails, it returns `{}`.
- The only existing test file is `tests/test_frete.py`.

## Inputs
Files to read: `src/fretes/relatorio.py`, `tests/test_frete.py` (for import style and test conventions).

## Task and scope
1. Create `tests/test_relatorio.py`.
2. Normal file: write a JSON list of orders to a temp file (pytest `tmp_path`), call `gera_relatorio`, and assert the exact `qtd`, `soma` and `media` values.
3. Missing file: call `gera_relatorio` with a path that doesn't exist inside `tmp_path` and assert it returns `{}`.
Out of scope: other cases (empty list, invalid JSON, orders missing `"total"`) and any change to `src/fretes/relatorio.py`, because the request covers only these two cases.

## Constraints
- Don't modify `src/fretes/relatorio.py`, even if a test exposes behavior that looks wrong. Report it instead.
- Don't add new dependencies, fixtures files, or helpers beyond what these two tests need.

## Done when
- `python -m pytest tests/test_relatorio.py` passes with both tests.
- `python -m pytest` passes (existing tests still green).

## Autonomy
Can do without asking: create `tests/test_relatorio.py`, run pytest.
Assumptions (say if any is wrong):
- confirm: the test file is named `tests/test_relatorio.py`.
- confirm: the package is importable as `fretes` in the test environment (e.g. installed with `pip install -e .[dev]`); follow whatever `tests/test_frete.py` does.
Before assuming anything not listed here, investigate the code.

## Response format
1. Summary in up to 3 sentences.
2. Files changed, one per line, with why.
3. Verification: commands run and results.
4. Risks and open items (up to 5; omit if none).
```

**O que mudou:**
- Added the facts I read (Python/pytest versions, the function's return shape, `{}` on load failure) and pointed to `tests/test_frete.py` for conventions.
- Set the scope (two cases only, and `relatorio.py` stays as is) and made "done" checkable with `python -m pytest`.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
