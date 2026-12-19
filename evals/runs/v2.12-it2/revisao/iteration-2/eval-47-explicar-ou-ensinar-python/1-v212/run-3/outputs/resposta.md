**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explique para que serve o `pyproject.toml`, usando o arquivo deste projeto como exemplo.

## Contexto
- Projeto Python `fretes` com layout `src/` (`src/fretes/frete.py`, `src/fretes/relatorio.py`) e testes em `tests/test_frete.py`.
- O `pyproject.toml` tem hoje as tabelas `[project]` (name, version `0.3.0`, `requires-python = ">=3.12"`, `dependencies = ["requests>=2.32"]`), `[project.optional-dependencies]` (`dev = ["pytest>=8"]`) e `[tool.pytest.ini_options]` (`testpaths = ["tests"]`). Não tem tabela `[build-system]`.

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
Explique o que é o arquivo, que problema ele resolve e quem o lê (pip, ferramentas de build, pytest e outras ferramentas via `[tool.*]`). Passe por cada tabela do arquivo deste projeto dizendo o que ela faz na prática. Mencione o papel de `[build-system]`, que existe no padrão e não aparece neste arquivo.
Fora do escopo: alterar o `pyproject.toml` ou qualquer outro arquivo, porque o pedido é só de entendimento.

## Autonomia
Suposições: quem lê já programa em Python, mas nunca entendeu o papel do arquivo; confirme: o nível e se compara com `setup.py`/`requirements.txt` (incluí só como referência rápida) (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), seguindo as tabelas do `pyproject.toml` do projeto.
3. Exemplo mínimo executável neste projeto (ex.: `pip install -e ".[dev]"` e `pytest`, dizendo que parte do arquivo cada comando usa).
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Usei o `pyproject.toml` real do projeto como base da explicação, tabela por tabela.
- Pus em Suposições o nível de quem lê e a comparação com `setup.py`/`requirements.txt`, para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
