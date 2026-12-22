**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explique para que serve o `pyproject.toml`, usando como exemplo o deste projeto.

## Contexto
O projeto `fretes` tem código em `src/fretes/` (`frete.py`, `relatorio.py`) e testes em `tests/test_frete.py`. O `pyproject.toml` atual tem três blocos: `[project]` (name `fretes`, version `0.3.0`, `requires-python = ">=3.12"`, dependencies `requests>=2.32`), `[project.optional-dependencies]` (grupo `dev` com `pytest>=8`) e `[tool.pytest.ini_options]` (`testpaths = ["tests"]`).

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
Explique o papel do arquivo e o que cada bloco do `pyproject.toml` deste projeto faz, e como ele é usado na prática (instalar o projeto, instalar as dependências de dev, rodar os testes). Fora do escopo: alterar o arquivo ou o projeto, porque a tarefa é só de explicação.

## Autonomia
Suposições: quem lê já programa em Python, mas nunca entendeu bem empacotamento e configuração de projeto (confirme: o nível); o objetivo é entender o arquivo deste projeto, não publicar pacote no PyPI (confirme:). Diga se alguma suposição estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), bloco por bloco do arquivo deste projeto.
3. Exemplo mínimo executável: os comandos para instalar o projeto com o grupo `dev` e rodar os testes.
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Pus o exemplo no `pyproject.toml` real do projeto (`fretes`, com `requests`, o grupo `dev` e a config do pytest) no lugar de uma explicação genérica.
- Marquei o seu nível e para que você vai usar isso como suposições, para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
