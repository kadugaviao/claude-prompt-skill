**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`, covering a normal file and a missing file. There are no tests for it yet.

## Context
- Python >=3.12, pytest>=8 (dev extra in `pyproject.toml`), `testpaths = ["tests"]`.
- `gera_relatorio(caminho)` runs `json.load` on the file at that path. If loading fails it returns `{}`. Otherwise it treats the content as a list of orders with a `"total"` key and returns `{"qtd", "soma", "media"}`.
- `tests/test_frete.py` already exists. No test file covers `relatorio.py`.

## Inputs
Files to read: `src/fretes/relatorio.py`, `tests/test_frete.py` (to match how it imports and its style), `pyproject.toml`.

## Task and scope
1. Create `tests/test_relatorio.py`, importing the module the same way `tests/test_frete.py` does.
2. Normal file: write a JSON list of orders to a temporary file (pytest's `tmp_path`) and assert the exact `qtd`, `soma` and `media` values.
3. Missing file: pass a path inside `tmp_path` that doesn't exist and assert the result is `{}`.
Out of scope: changing `src/fretes/relatorio.py`, and testing other cases (empty list, invalid JSON, orders without `"total"`), because the request asks for these two cases only.

## Constraints
- Use only pytest and the standard library. Don't add dependencies.
- Don't write fixture files into the repo. Create them in `tmp_path`.
- Don't add abstractions, helpers or parametrization the two cases don't need.

## Done when
- `pytest tests/test_relatorio.py` passes with both tests.
- `pytest` (full suite) still passes.

## Autonomy
Allowed without asking: creating `tests/test_relatorio.py` and running pytest. · Ask before: editing `src/fretes/relatorio.py` or any existing test.
Assumptions: the test file is `tests/test_relatorio.py`; "missing file" means a path that doesn't exist (confirm: no separate test for an unreadable file is wanted). Say if any of these is wrong.
Before assuming anything not listed here, check the code.

## Response format
1. Summary in up to 3 sentences.
2. Files changed, one per line, with why.
3. Verification: commands run and their results.
4. Risks and open items (up to 5; omit if none). Include any behavior of `gera_relatorio` you noticed that looks wrong, without fixing it.
```

**O que mudou:**
- I added real facts from the code: what the function returns, that `tmp_path` is available, and `tests/test_frete.py` as the style reference.
- I spelled out what's out of scope (changing `relatorio.py`, other edge cases), added a done check (`pytest`), and the test only asks for odd behavior to be reported, not fixed.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
