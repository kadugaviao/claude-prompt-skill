**Tipo:** Implementar código · **Modo:** normal · **Esforço:** padrão

```text
Write unit tests for `gera_relatorio` in `src/fretes/relatorio.py` covering two cases: a normal file and a missing file. There are no tests for it yet.

## Contexto
- Python >=3.12, pytest>=8 (dev extra in `pyproject.toml`), `testpaths = ["tests"]`.
- `gera_relatorio(caminho)` reads a JSON list of orders, each with a `"total"` key, and returns `{"qtd", "soma", "media"}`. If loading fails, it returns `{}`.
- The only existing test file is `tests/test_frete.py`.

## Insumos
Arquivos a ler: `src/fretes/relatorio.py`, `tests/test_frete.py` (for import style and conventions).

## Tarefa e escopo
1. Create `tests/test_relatorio.py`.
2. Normal file: write a small JSON list of orders into a temporary file with pytest's `tmp_path`, then assert the exact `qtd`, `soma` and `media` values.
3. Missing file: pass a path that doesn't exist under `tmp_path` and assert the result is `{}`.
Fora do escopo: changing `src/fretes/relatorio.py` and adding other cases (empty list, malformed JSON, missing `"total"`), because the request asks for these two cases only.

## Restrições
- Use only pytest and the standard library, because pytest is the only dev dependency.
- Don't add abstractions, helpers or configurability that weren't asked for.
- Tests must not depend on files outside `tmp_path`.

## Pronto quando
- `pytest tests/test_relatorio.py` passes with both tests.
- `pytest` passes, so `tests/test_frete.py` still works.

## Autonomia
Pode fazer sem perguntar: create and edit `tests/test_relatorio.py`, run pytest · Pergunte antes de: editing any file under `src/`, adding dependencies.
Suposições: test file name `tests/test_relatorio.py` (confirm:); the expected result for a missing file is `{}`, matching current behavior (confirm:). If you notice suspicious behavior in `gera_relatorio` while writing the tests, report it under Riscos instead of fixing it. Say if any of these assumptions is wrong.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

**O que mudou:**
- I added what the reads showed: the pytest setup, what `gera_relatorio` returns on success and on failure, and `tests/test_frete.py` as a style reference.
- I set the scope: `relatorio.py` stays unchanged, and other edge cases are out unless you ask for them.
- I added the test commands that define done, plus a Suposições line saying a missing file should return `{}` (please confirm).

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
