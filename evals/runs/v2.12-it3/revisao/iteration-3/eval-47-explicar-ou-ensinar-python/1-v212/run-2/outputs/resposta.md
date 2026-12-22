**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explique para que serve o `pyproject.toml`, usando como exemplo o deste projeto. Nunca entendi direito.

## Contexto
- O projeto `fretes` (versão 0.3.0) tem o código em `src/fretes/` (`frete.py`, `relatorio.py`) e os testes em `tests/test_frete.py`.
- O `pyproject.toml` tem três tabelas: `[project]` (name, version, `requires-python = ">=3.12"`, `dependencies = ["requests>=2.32"]`), `[project.optional-dependencies]` (`dev = ["pytest>=8"]`) e `[tool.pytest.ini_options]` (`testpaths = ["tests"]`).

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
Explique o que é o arquivo, que problema ele resolve e quem o lê (pip, ferramentas de build, pytest). Passe por cada tabela do `pyproject.toml` do projeto e diga o que cada campo faz na prática. Fora do escopo: alterar o arquivo, porque o pedido é só uma explicação.

## Restrições
- Não edite nenhum arquivo, porque a tarefa é só de leitura.

## Autonomia
Suposições: confirme: quem lê já programa em Python, mas não conhece empacotamento; o objetivo é entender o arquivo, não publicar um pacote (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), seguindo as tabelas do `pyproject.toml` do projeto.
3. Exemplo mínimo executável neste projeto (ex.: os comandos que usam o arquivo, como instalar com os extras `dev` e rodar os testes).
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Acrescentei o conteúdo real do seu `pyproject.toml` para a explicação partir dele.
- Defini o nível de quem lê e o formato da resposta: resumo, explicação, exemplo e armadilhas.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
