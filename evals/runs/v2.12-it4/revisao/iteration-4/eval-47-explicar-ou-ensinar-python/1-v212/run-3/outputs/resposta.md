**Tipo:** Explicar ou ensinar · **Modo:** normal · **Esforço:** padrão

```text
Me explica para que serve o `pyproject.toml`, usando o deste projeto como exemplo. Nunca entendi direito.

## Contexto
O projeto `fretes` (versão 0.3.0) tem um `pyproject.toml` na raiz com três seções: `[project]` (nome, versão, `requires-python = ">=3.12"`, `dependencies = ["requests>=2.32"]`), `[project.optional-dependencies]` (`dev = ["pytest>=8"]`) e `[tool.pytest.ini_options]` (`testpaths = ["tests"]`). O código fica em `src/` e os testes em `tests/`. O arquivo não tem uma seção `[build-system]`.

## Insumos
Arquivos a ler: `pyproject.toml`, a estrutura de `src/`.

## Tarefa e escopo
Explique o que é o arquivo, que problema ele resolve e quem o lê (pip, ferramentas de build, pytest e outras ferramentas). Depois explique cada seção do arquivo deste projeto, linha a linha. Fora do escopo: alterar o `pyproject.toml` ou qualquer outro arquivo, porque a tarefa é só de leitura.

## Autonomia
Suposições: quem lê já usa Python, mas não conhece empacotamento (confirme: o nível); a explicação é para entender o próprio projeto, não para publicar um pacote (confirme). Diga se alguma estiver errada.
Antes de afirmar algo sobre este projeto que não esteja nesta lista, confira no código.

## Formato da resposta
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras), passando por cada seção do `pyproject.toml` deste projeto.
3. Exemplo mínimo executável nesta stack (ex.: comandos que leem este arquivo).
4. Armadilhas comuns (3–5).
```

**O que mudou:**
- Juntei os fatos que li no `pyproject.toml` (seções, versões e a falta de `[build-system]`), para a explicação partir do seu arquivo.
- Defini o nível de quem lê e o objetivo como suposições para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
