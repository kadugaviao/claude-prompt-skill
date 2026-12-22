**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`. There are none yet. Cover a normal file and a missing file.

## Context
- Python >=3.12, pytest >=8 (dev extra in `pyproject.toml`), `testpaths = ["tests"]`.
- `gera_relatorio(caminho)` loads a JSON list of orders from `caminho`, sums each order's `"total"`, and returns `{"qtd", "soma", "media"}`. On any exception while loading it returns `{}`.
- The only existing test file is `tests/test_frete.py`.

## Inputs
Files to read: `src/fretes/relatorio.py`, `tests/test_frete.py` (for import style and test conventions).

## Task and scope
Create `tests/test_relatorio.py` with at least:
1. Normal file: write a JSON file with a few orders that have known `"total"` values. Assert the exact `qtd`, `soma` and `media`.
2. Missing file: call it with a path that does not exist and assert it returns `{}`.
Out of scope: changing `src/fretes/relatorio.py`. This task only adds tests.

## Constraints
- Build test files in pytest's `tmp_path`, not in fixtures committed to the repo.
- Follow the import style used in `tests/test_frete.py`.
- Don't add abstractions, helpers, options or dependencies nobody asked for.

## Done when
- `pytest` passes, including the new tests.
- `pytest tests/test_relatorio.py -v` lists both cases.

## Autonomy
You may, without asking: create `tests/test_relatorio.py` and run pytest.
Ask before: changing `src/fretes/relatorio.py` or `pyproject.toml`.
Assumptions: the normal case uses integer or simple float totals, so `media` can be compared exactly or with `pytest.approx` (confirm: are extra edge cases like an empty list or invalid JSON wanted? They are not included now). Tell me if any of these is wrong.
Before assuming anything not on this list, check the code.

## Response format
1. Summary in up to 3 sentences.
2. Files changed, one per line, with the reason.
3. Verification: commands run and results.
4. Risks and open issues: behavior of `gera_relatorio` that looked questionable while you wrote the tests, reported but not fixed (up to 5; omit if none).
```

**O que mudou:**
- Added the facts I read (the return shape, the `{}` on error, pytest config) and pointed to `tests/test_frete.py` so the tests match its style.
- Limited the task to adding tests, with `pytest` passing as the done check. Anything else that looks wrong in `gera_relatorio` gets reported, not fixed.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
