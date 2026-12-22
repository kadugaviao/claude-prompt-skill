**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Explique para que serve o arquivo `pyproject.toml` em projetos Python, usando como exemplo o `pyproject.toml` deste projeto.

## Contexto
- Projeto `fretes`, código em `src/fretes/` (`frete.py`, `relatorio.py`) e testes em `tests/test_frete.py`.
- O `pyproject.toml` atual tem as seções `[project]` (name, version, requires-python, dependencies), `[project.optional-dependencies]` (grupo `dev` com `pytest>=8`) e `[tool.pytest.ini_options]` (`testpaths`). Não tem seção `[build-system]`.

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
Explique o papel do arquivo e passe por cada seção deste `pyproject.toml`, dizendo o que ela faz e quem a lê (pip, ferramentas de build, pytest). Mostre os comandos do dia a dia que usam o arquivo neste projeto (ex.: instalar o pacote com o extra `dev`, rodar os testes).
Fora do escopo: alterar o `pyproject.toml` ou outros arquivos, porque o pedido é só uma explicação.

## Autonomia
Suposições: quem lê já programa em Python, mas nunca entendeu o arquivo; confirme: o nível e se usa `requirements.txt`, `setup.py` ou Poetry hoje, para comparar com o que já conhece. Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), seção por seção do arquivo deste projeto.
3. Exemplo mínimo executável: comandos para instalar e testar este projeto usando o `pyproject.toml`.
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Usei o `pyproject.toml` real do projeto como exemplo e pedi a explicação seção por seção.
- Registrei como fato que falta a seção `[build-system]`, sem dizer se isso é um problema. Isso fica para a explicação.
- Deixei o seu nível de conhecimento como suposição para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
