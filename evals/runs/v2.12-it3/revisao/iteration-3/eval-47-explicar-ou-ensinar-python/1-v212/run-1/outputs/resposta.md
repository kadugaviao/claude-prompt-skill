**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explica para que serve o `pyproject.toml`, usando como exemplo o deste projeto. Nunca entendi direito.

## Contexto
O projeto `fretes` tem layout `src/` (`src/fretes/frete.py`, `src/fretes/relatorio.py`) e testes em `tests/test_frete.py`. O `pyproject.toml` atual tem as seções `[project]` (name `fretes`, version `0.3.0`, `requires-python = ">=3.12"`, `dependencies = ["requests>=2.32"]`), `[project.optional-dependencies]` (`dev = ["pytest>=8"]`) e `[tool.pytest.ini_options]` (`testpaths = ["tests"]`). Não há seção `[build-system]`.

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
Explique o papel do arquivo, passando por cada seção do `pyproject.toml` deste projeto: o que ela faz e qual ferramenta a lê. Fora do escopo: alterar o `pyproject.toml` ou outros arquivos, porque a tarefa é só explicar.

## Autonomia
Suposições: confirme: quem lê já programa em Python, mas nunca configurou empacotamento nem dependências por esse arquivo; o objetivo é entender o arquivo para mexer nele no dia a dia, não publicar pacote (diga se alguma estiver errada).

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), seção por seção do arquivo deste projeto.
3. Exemplo mínimo executável neste projeto (ex.: um comando que usa o `pyproject.toml`, com o que ele faz).
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Ancorei a explicação no `pyproject.toml` real do projeto, com as seções e valores que ele tem hoje.
- Acrescentei o nível de quem lê e o objetivo como suposições para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
