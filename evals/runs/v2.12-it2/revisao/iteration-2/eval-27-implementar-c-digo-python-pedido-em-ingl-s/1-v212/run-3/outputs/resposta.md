**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py`, covering a normal file and a missing file.

## Contexto
- Python >=3.12, pytest>=8 (dev extra in `pyproject.toml`), `testpaths = ["tests"]`.
- `gera_relatorio(caminho)` loads a JSON list of orders with `json.load(open(caminho))`, sums `p["total"]`, and returns `{"qtd", "soma", "media"}`. Any exception while loading is caught by a bare `except:` and it returns `{}`.
- The only existing test file is `tests/test_frete.py`; there are no tests for `relatorio.py`.

## Insumos
Arquivos a ler: `src/fretes/relatorio.py`, `tests/test_frete.py` (to follow its import style and conventions).

## Tarefa e escopo
1. Create `tests/test_relatorio.py`.
2. Normal file: write a JSON list of orders with known `total` values to a temp file (pytest `tmp_path`), call `gera_relatorio`, and assert `qtd`, `soma` and `media`.
3. Missing file: call it with a path under `tmp_path` that doesn't exist and assert the result.
Fora do escopo: changing `src/fretes/relatorio.py`, because the request is only for tests.

## Restrições
- Use temp files only; don't commit JSON fixtures or read real data files.
- Don't add new dependencies; pytest only.
- Don't add abstractions, helpers or parametrization the two cases don't need.

## Pronto quando
- `pytest tests/test_relatorio.py` passes with both tests.
- `pytest` (full suite) passes.

## Autonomia
Pode fazer sem perguntar: create and edit `tests/test_relatorio.py`, run pytest. · Pergunte antes de: modifying any file under `src/`.
Suposições: tests assert the current behavior (including `{}` for the missing file) — confirm: or should they assert a different expected behavior? If you notice behavior that looks like a bug (e.g. other inputs), list it under risks instead of fixing it. Tell me if any of these is wrong.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- Added the facts from reading the code: pytest config, what the function returns today (`{}` on any load error), and that only `tests/test_frete.py` exists.
- Set the scope to tests only, with temp files via `tmp_path`, and added a stopping point before changing anything in `src/`.
- Added concrete pytest commands for "done", and an assumption for you to confirm: the tests lock in current behavior.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
