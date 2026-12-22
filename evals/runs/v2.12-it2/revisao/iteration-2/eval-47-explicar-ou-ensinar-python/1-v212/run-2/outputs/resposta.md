**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explique para que serve o `pyproject.toml`, usando o arquivo deste projeto como exemplo. Nunca entendi direito.

## Contexto
O projeto `fretes` (código em `src/fretes/`, testes em `tests/`) tem um `pyproject.toml` com as seções `[project]` (name, version 0.3.0, requires-python >=3.12, dependencies `requests>=2.32`), `[project.optional-dependencies]` (grupo `dev` com `pytest>=8`) e `[tool.pytest.ini_options]` (testpaths = ["tests"]).

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
Explique o papel do arquivo no ecossistema Python e o que cada seção do `pyproject.toml` deste projeto faz, e em que comandos do dia a dia cada uma entra (instalar o projeto, instalar o extra `dev`, rodar o pytest). Se fizer sentido, compare com o que ele substitui (`setup.py`, `requirements.txt`, `setup.cfg`).
Fora do escopo: alterar o `pyproject.toml` ou outros arquivos, porque a tarefa é só de leitura.

## Autonomia
Suposições: confirme: quem lê já programa em Python, mas não conhece empacotamento (build backend, PEPs); a explicação serve para entender e mexer no arquivo deste projeto (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), seção por seção do arquivo deste projeto.
3. Exemplo mínimo executável na stack do usuário (comandos para instalar o projeto com o extra `dev` e rodar os testes).
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Ancorei a explicação no `pyproject.toml` real do projeto (seções e versões lidas).
- Assumi seu nível e o uso que você vai fazer, marcados em Suposições para você confirmar.
- Pedi um formato com resumo, explicação seção por seção, comandos para testar e armadilhas comuns.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
