**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Explique para que serve o arquivo `pyproject.toml` num projeto Python, usando o `pyproject.toml` deste projeto como exemplo.

## Contexto
O projeto `fretes` (versão 0.3.0) tem o código em `src/fretes/` (`frete.py`, `relatorio.py`) e os testes em `tests/test_frete.py`. O `pyproject.toml` atual tem as seções `[project]` (com `requires-python = ">=3.12"` e `dependencies = ["requests>=2.32"]`), `[project.optional-dependencies]` (com `dev = ["pytest>=8"]`) e `[tool.pytest.ini_options]` (com `testpaths = ["tests"]`). Não tem seção `[build-system]`.

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
1. Explique o papel geral do arquivo e qual problema ele resolve.
2. Percorra cada seção do `pyproject.toml` deste projeto e diga o que ela faz e quem lê essa seção (pip, ferramenta de build, pytest).
3. Mostre comandos que usam esse arquivo neste projeto (ex.: instalar o projeto com os extras `dev`, rodar os testes).
Fora do escopo: alterar o `pyproject.toml` ou qualquer outro arquivo, porque a tarefa é só de leitura.

## Autonomia
Suposições: quem pergunta já programa em Python, mas nunca entendeu o papel do arquivo; explique sem jargão que não tenha definido (confirme: o nível). A explicação serve para entender o projeto atual, não para publicar pacote (confirme:). Diga se alguma suposição estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), seção por seção do arquivo deste projeto.
3. Exemplo mínimo executável: comandos para instalar o projeto com os extras `dev` e rodar os testes.
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- O pedido virou uma explicação baseada no `pyproject.toml` real do projeto, com cada seção identificada.
- Acrescentei suposições sobre o seu nível e sobre o objetivo, para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
