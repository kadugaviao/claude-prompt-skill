**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Explique para que serve o `pyproject.toml`, usando como exemplo o arquivo deste projeto.

## Contexto
O projeto `fretes` (versão 0.3.0) tem `pyproject.toml` na raiz, com código em `src/` e testes em `tests/`. O arquivo hoje tem três blocos:
- `[project]`: `name`, `version`, `requires-python = ">=3.12"` e `dependencies = ["requests>=2.32"]`
- `[project.optional-dependencies]`: `dev = ["pytest>=8"]`
- `[tool.pytest.ini_options]`: `testpaths = ["tests"]`
O arquivo não tem seção `[build-system]`.

## Insumos
Arquivos a ler: `pyproject.toml`; a estrutura de `src/`, para ligar o nome do pacote ao código.

## Tarefa e escopo
Explique o papel do arquivo no ecossistema Python. Depois explique o que cada bloco deste arquivo faz e quando cada um é usado (ao instalar, ao rodar testes). Explique também o que significa a ausência de `[build-system]`, sem alterar nada.
Fora do escopo: alterar o `pyproject.toml` ou outros arquivos, porque a tarefa é só explicar.

## Autonomia
Suposições: quem lê sabe Python básico, mas nunca entendeu bem empacotamento e gerenciamento de dependências; confirme: o objetivo é entender o arquivo para mexer nele no dia a dia (adicionar dependência, rodar testes), não publicar o pacote no PyPI. Diga se alguma estiver errada.
Antes de afirmar algo sobre o projeto que não está nesta lista, confira no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), seguindo os blocos do arquivo deste projeto.
3. Exemplo mínimo executável neste projeto (ex.: o comando de instalação com o extra `dev`, depois o comando que roda os testes).
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Incluí o conteúdo real do seu `pyproject.toml` como contexto, para a explicação usar o seu arquivo como exemplo, não um genérico.
- Escrevi uma suposição sobre o seu nível e o seu objetivo (dia a dia, não publicar no PyPI). Corrija se estiver errada.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
