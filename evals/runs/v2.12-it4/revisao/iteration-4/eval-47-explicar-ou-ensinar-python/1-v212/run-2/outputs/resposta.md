**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explique para que serve o `pyproject.toml`, usando o arquivo deste projeto como exemplo.

## Contexto
- O projeto `fretes` (versão 0.3.0) usa layout `src/`: `src/fretes/frete.py`, `src/fretes/relatorio.py` e testes em `tests/test_frete.py`.
- O `pyproject.toml` tem três tabelas: `[project]` (com `requires-python = ">=3.12"` e `dependencies = ["requests>=2.32"]`), `[project.optional-dependencies]` (com `dev = ["pytest>=8"]`) e `[tool.pytest.ini_options]` (com `testpaths = ["tests"]`). Não tem uma tabela `[build-system]`.

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
Explique o papel do arquivo e o que cada tabela deste projeto faz na prática: quem lê cada uma (pip, ferramentas de build, pytest) e quando. Diga também o que ele substitui ou concentra (por exemplo `setup.py`, `requirements.txt`, `setup.cfg`). Fora do escopo: alterar o arquivo, porque o pedido é só entender.

## Restrições
- Não edite nenhum arquivo, porque a tarefa é só de leitura.

## Autonomia
Suposições: quem lê já programa em Python, mas não conhece o empacotamento (confirme: o nível); o objetivo é entender o arquivo, não publicar o pacote (confirme:). Diga se alguma estiver errada.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), passando pelas tabelas deste `pyproject.toml`.
3. Exemplo mínimo executável neste projeto (ex.: o comando que instala com o extra `dev` e o que roda os testes), dizendo qual parte do arquivo cada comando usa.
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Pus como exemplo o `pyproject.toml` deste projeto (`fretes`), com as tabelas que ele tem hoje.
- Defini a tarefa como só de leitura e deixei registrada a suposição sobre o seu nível.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
