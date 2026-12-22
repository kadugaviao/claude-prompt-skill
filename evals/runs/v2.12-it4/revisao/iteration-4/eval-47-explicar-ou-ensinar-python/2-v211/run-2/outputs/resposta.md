**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explique para que serve o arquivo `pyproject.toml`, usando o `pyproject.toml` deste projeto como exemplo.

## Contexto
O projeto `fretes` (código em `src/fretes/`, testes em `tests/`) tem um `pyproject.toml` com estas seções: `[project]` (name, version, requires-python, dependencies), `[project.optional-dependencies]` (grupo `dev`) e `[tool.pytest.ini_options]` (testpaths). Não há `requirements.txt` nem `setup.py` no repositório.

## Insumos
Arquivos a ler: `pyproject.toml`, e `src/fretes/` e `tests/` se precisar mostrar onde cada configuração faz efeito.

## Tarefa e escopo
Explique o papel do arquivo no ecossistema Python e o que cada seção do `pyproject.toml` deste projeto faz, linha por linha. Diga quais ferramentas leem cada seção e o que muda na prática (instalar o projeto, instalar as dependências de dev, rodar o pytest). Fora do escopo: alterar o arquivo, porque o pedido é só uma explicação.

## Autonomia
Suposições: quem lê já programa em Python mas nunca entendeu bem o empacotamento (confirme: o nível); a explicação é para usar no dia a dia deste projeto, não para publicar no PyPI (confirme: o objetivo). Diga se alguma delas estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), seção por seção do arquivo do projeto.
3. Exemplo mínimo executável: os comandos para instalar o projeto com as dependências de dev e rodar os testes.
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Ancorei a explicação no `pyproject.toml` real do projeto (seções `[project]`, `optional-dependencies`, `tool.pytest`).
- Pus como suposições o nível de quem lê e o uso (dia a dia, não publicação), para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
