**Type:** Implementar código · **Mode:** normal · **Effort:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`. It has no tests yet. Cover two cases: a normal file and a missing file.

## Context
- Python >=3.12. pytest>=8 is a `dev` extra. `[tool.pytest.ini_options]` sets `testpaths = ["tests"]`.
- `gera_relatorio(caminho)` runs `json.load(open(caminho))` inside a bare `try/except` that returns `{}`. Otherwise it returns `{"qtd": len(pedidos), "soma": soma, "media": soma / len(pedidos)}`, where `soma` adds up each item's `p["total"]`.
- `tests/test_frete.py` is the only test file today.

## Inputs
Files to read: `src/fretes/relatorio.py`, `tests/test_frete.py` (for the import style and test conventions).

## Task and scope
1. Create `tests/test_relatorio.py`.
2. Normal file: write a JSON list of orders with a `total` field to a temp file (pytest `tmp_path`). Assert the exact `qtd`, `soma` and `media` values.
3. Missing file: pass a path that does not exist inside `tmp_path` and assert the result is `{}`.
Out of scope: changing `src/fretes/relatorio.py`, because the request is only for tests. Other edge cases (empty list, malformed JSON, missing `total` key) are also out of scope unless you are asked for them.

## Constraints
- Follow the import style and conventions in `tests/test_frete.py`.
- Use only pytest and the standard library. Do not add dependencies.
- Do not add abstractions, options or configurability that were not asked for.

## Done when
- `pytest tests/test_relatorio.py` passes with both tests.
- `pytest` (the full suite) still passes.

## Autonomy
You may do without asking: create `tests/test_relatorio.py` and run pytest. · Ask before: editing `src/fretes/relatorio.py` or adding a dependency.
Assumptions: confirm: the expected result for a missing file is the current behavior (`{}`), not an exception. confirm: "normal file" means a non-empty JSON list of objects with numeric `total`. Say if either is wrong.
Before assuming anything not on this list, check the code.

## Response format
1. Summary in up to 3 sentences.
2. Files changed, one per line, with the reason.
3. Verification: commands run and their results.
4. Risks and open items, such as behaviors you noticed but did not test (up to 5; omit if none).
```

**What changed:**
- I added the project facts: pytest via the `dev` extra, `testpaths`, and that a missing file currently returns `{}`.
- The prompt now points the executor to `tests/test_frete.py` so it copies the existing import style.
- I set the scope (only the test file, no edits to `relatorio.py`) and made "done" a concrete pytest command.

Do you want me to run this prompt now?
sim: I run it · ajuste: I rewrite only the affected part · "usa o original": I run your request without the rewrite · não: I stop here
