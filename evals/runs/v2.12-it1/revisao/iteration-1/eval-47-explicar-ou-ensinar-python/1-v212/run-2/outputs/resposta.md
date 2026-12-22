**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Explique para que serve o arquivo `pyproject.toml` em projetos Python, usando o deste projeto como exemplo.

## Contexto
O projeto `fretes` tem código em `src/fretes/` (`frete.py`, `relatorio.py`) e testes em `tests/test_frete.py`. O `pyproject.toml` atual tem as tabelas `[project]` (name, version = "0.3.0", requires-python = ">=3.12", dependencies = ["requests>=2.32"]), `[project.optional-dependencies]` (dev = ["pytest>=8"]) e `[tool.pytest.ini_options]` (testpaths = ["tests"]). Não há tabela `[build-system]`.

## Insumos
Arquivos a ler: `pyproject.toml`

## Tarefa e escopo
Explique o papel do arquivo e de cada seção que existe nele hoje, e onde ele entra no dia a dia (instalar o projeto, instalar as dependências de dev, rodar os testes). Compare rapidamente com `requirements.txt` e `setup.py`, já que costumam aparecer junto.
Fora do escopo: alterar o `pyproject.toml` ou qualquer outro arquivo, porque a tarefa é só de leitura.

## Autonomia
Suposições: quem pergunta já programa em Python, mas nunca entendeu o papel desse arquivo (confirme: o nível); o objetivo é entender, não preparar estudo ou entrevista (confirme). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), seção por seção do `pyproject.toml` do projeto.
3. Exemplo mínimo executável com este projeto (ex.: o comando para instalar com o extra `dev` e rodar os testes).
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Acrescentei o conteúdo real do seu `pyproject.toml` (e o fato de não ter `[build-system]`), para a explicação usar o seu projeto como exemplo.
- Defini o formato da resposta (resumo, explicação seção por seção, exemplo com comandos, armadilhas) e incluí a comparação com `requirements.txt`/`setup.py`.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
