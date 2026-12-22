**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explique para que serve o arquivo `pyproject.toml` em projetos Python, usando o `pyproject.toml` deste projeto como exemplo.

## Contexto
O projeto `fretes` (versão 0.3.0) tem esta estrutura: `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py` e `pyproject.toml` na raiz. O `pyproject.toml` tem as tabelas `[project]` (name, version, requires-python = ">=3.12", dependencies = ["requests>=2.32"]), `[project.optional-dependencies]` (dev = ["pytest>=8"]) e `[tool.pytest.ini_options]` (testpaths = ["tests"]). Não tem tabela `[build-system]`.

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
Explique o papel do arquivo e o que cada seção dele faz, mostrando como cada uma afeta o uso diário do projeto (instalar, rodar testes). Fora do escopo: alterar o `pyproject.toml` ou qualquer outro arquivo, porque a tarefa é só de leitura.

## Autonomia
Suposições: quem lê já programa em Python mas nunca entendeu o papel desse arquivo; confirme: se a explicação deve citar ferramentas específicas (pip, uv, poetry) ou ficar genérica. Diga se alguma estiver errada.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), seção por seção do `pyproject.toml` deste projeto.
3. Exemplo mínimo executável neste projeto (comandos de terminal).
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Mudei a explicação genérica para uma que usa o `pyproject.toml` real do projeto `fretes`, com as seções que ele tem hoje.
- Defini o formato da resposta e marquei o nível de quem lê como suposição para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
