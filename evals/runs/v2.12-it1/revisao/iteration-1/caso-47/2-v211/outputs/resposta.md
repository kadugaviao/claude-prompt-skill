**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explica para que serve o `pyproject.toml`, usando o deste projeto como exemplo. Nunca entendi direito.

## Contexto
- O projeto `fretes` tem `pyproject.toml` na raiz, código em `src/fretes/` (`frete.py`, `relatorio.py`) e testes em `tests/test_frete.py`.
- O `pyproject.toml` atual tem as tabelas `[project]` (name, version `0.3.0`, `requires-python = ">=3.12"`, `dependencies = ["requests>=2.32"]`), `[project.optional-dependencies]` (`dev = ["pytest>=8"]`) e `[tool.pytest.ini_options]` (`testpaths = ["tests"]`).
- O arquivo não tem a tabela `[build-system]`.

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
Explique o papel do `pyproject.toml` no ecossistema Python e o que cada tabela do arquivo deste projeto faz, linha a linha. Diga como ele se relaciona com o que eu talvez já tenha visto (`requirements.txt`, `setup.py`) e quais comandos do dia a dia leem esse arquivo. Fora do escopo: alterar o `pyproject.toml` ou qualquer outro arquivo, porque o pedido é só uma explicação.

## Autonomia
Suposições: confirme: quem lê já programa em Python, mas nunca entendeu empacotamento nem configuração de projeto; o objetivo é entender o arquivo, sem precisar publicar pacote (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), passando pelas tabelas do `pyproject.toml` deste projeto.
3. Exemplo mínimo executável neste projeto (ex.: comandos de instalação e de teste que usam o arquivo).
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Ancorei a explicação no `pyproject.toml` real do projeto, com as tabelas que ele tem hoje e a ausência de `[build-system]`.
- Coloquei o seu nível e o objetivo (só entender, sem publicar pacote) como suposições para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
