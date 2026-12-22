**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explique para que serve o `pyproject.toml` em projetos Python, usando o `pyproject.toml` deste projeto como exemplo.

## Contexto
O projeto `fretes` (versão 0.3.0) tem `pyproject.toml` na raiz, além das pastas `src/`, `tests/` e `logs/`. O arquivo tem estas seções: `[project]` (com `name`, `version`, `requires-python = ">=3.12"`, `dependencies = ["requests>=2.32"]`), `[project.optional-dependencies]` (com `dev = ["pytest>=8"]`) e `[tool.pytest.ini_options]` (com `testpaths = ["tests"]`).

## Insumos
Arquivos a ler: `pyproject.toml`; a estrutura de `src/` e de `tests/`, se precisar dela para o exemplo.

## Tarefa e escopo
Explique o que é o arquivo, que problema ele resolve, quem o lê (pip, ferramentas de build, pytest e outras ferramentas) e o que cada seção do arquivo deste projeto faz. Mostre como ele é usado na prática, por exemplo ao instalar o projeto com as dependências `dev`. Fora do escopo: alterar o arquivo, porque a tarefa é só de explicação.

## Restrições
- Não altere nenhum arquivo, porque a tarefa é só de leitura.

## Autonomia
Suposições: quem vai ler já programa em Python, mas nunca entendeu bem o papel desse arquivo (confirme: nível do leitor); a explicação é para entender o próprio projeto, não para uma prova ou entrevista, então não precisa de exercício (diga se alguma delas estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), passando pelas seções do `pyproject.toml` deste projeto.
3. Exemplo mínimo executável neste projeto (ex.: comandos para instalar com as dependências `dev` e rodar os testes).
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Usei o `pyproject.toml` real do projeto (`fretes`, `requests`, `pytest`) como base para o exemplo.
- Deixei como suposição o seu nível em Python (já programa, mas não conhece o arquivo) e pus o formato de resposta de quem ensina.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
