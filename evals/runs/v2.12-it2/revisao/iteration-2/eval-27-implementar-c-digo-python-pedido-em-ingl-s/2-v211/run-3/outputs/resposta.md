**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`, covering a normal file and a missing file. There are no tests for it yet.

## Context
- Python >=3.12, pytest>=8 is in the `dev` extra of `pyproject.toml`, and `testpaths = ["tests"]`.
- `gera_relatorio(caminho)` reads a JSON list of orders from `caminho`. Each order has a `"total"` key. It returns `{"qtd", "soma", "media"}`. If loading fails, it hits a bare `except:` and returns `{}`.
- The only existing test file is `tests/test_frete.py`, which covers `src/fretes/frete.py`.

## Inputs
Files to read: `src/fretes/relatorio.py`, `tests/test_frete.py` (for the import style and test conventions), `pyproject.toml`.

## Task and scope
1. Create `tests/test_relatorio.py`.
2. Normal file: write a JSON file with a few orders that have known `total` values. Assert the exact `qtd`, `soma` and `media`.
3. Missing file: pass a path that doesn't exist and assert what the function returns.
Out of scope: changing `src/fretes/relatorio.py`, because the request is only for tests.

## Restrictions
- Import `gera_relatorio` the same way `tests/test_frete.py` imports from `fretes`.
- Don't add abstractions, helpers, options or configurability that weren't asked for.

## Done when
- `python -m pytest tests/test_relatorio.py -v` passes, with at least the two cases above.
- `python -m pytest` still passes for the whole suite.

## Autonomy
You can do without asking: create `tests/test_relatorio.py` and run pytest.
Ask before: editing `src/fretes/relatorio.py`, adding dependencies, or changing the pytest config in `pyproject.toml`.
Assumptions (say if any is wrong):
- confirm: the tests pin the current behavior, so a missing file returns `{}`.
- confirm: input files are created in pytest's `tmp_path`, not committed as fixture files.
- confirm: only the two requested cases are covered (no empty list or malformed JSON). If you notice behavior that looks wrong, list it under risks and don't fix it.
Before assuming anything not on this list, investigate in the code.

## Response format
1. Summary in up to 3 sentences.
2. Files changed, one per line, with why.
3. Verification: commands run and their results.
4. Risks and open items (up to 5; omit if none).
```

**O que mudou:**
- Added what the function returns today and the existing test layout (`tests/test_frete.py`, pytest config), plus the exact pytest commands to verify.
- Made it explicit that `relatorio.py` stays unchanged, and listed assumptions for you to confirm: the tests pin current behavior, inputs go in `tmp_path`, and only the two cases are covered.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
