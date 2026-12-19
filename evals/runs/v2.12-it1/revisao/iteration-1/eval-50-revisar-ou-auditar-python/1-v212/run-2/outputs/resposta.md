**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função `calcula_frete` em `src/fretes/frete.py` atrás de problemas de segurança.

## Contexto
- Lib de frete da loja, Python 3.12 (`pyproject.toml`: `requires-python = ">=3.12"`, pytest em `tests/`).
- O `cupom` vem do usuário.
- O arquivo tem 13 linhas: uma tabela `TABELA` de UFs e `calcula_frete(uf, peso_kg, cupom=None)`, que consulta a tabela `cupons` em `fretes.db` via `sqlite3`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`

## Tarefa e escopo
Analise cada parâmetro de entrada (`uf`, `peso_kg`, `cupom`) e o que a função faz com ele. Para cada problema, monte uma entrada concreta que o explore ou faça a função quebrar.
Fora do escopo: `src/fretes/relatorio.py`, `tests/` e qualquer outro arquivo, porque o pedido limita a revisão a `src/fretes/frete.py`.

## Restrições
- Não altere código nem testes.
- Se rodar algum exemplo para confirmar, use um banco SQLite temporário ou em memória, não o `fretes.db`, porque a tarefa é só de leitura.
- Investigue antes de afirmar: separe o que você confirmou do que é suspeita.

## Pronto quando
- Cada achado tem o número da linha em `src/fretes/frete.py` e um exemplo de entrada que quebra (valores concretos de `uf`, `peso_kg` e/ou `cupom`).

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "quebra" vale tanto para exceção ou crash quanto para resultado indevido (por exemplo, frete errado ou abuso de desconto).
- confirme: "segurança" inclui validação de entrada nos três parâmetros, não só no `cupom`.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Tabela: linha | problema | entrada que quebra | como corrigir.
2. Suspeitas não confirmadas (até 5), cada uma com a linha.
```

**O que mudou:**
- Acrescentei uma coluna "entrada que quebra" na tabela, para atender ao seu "pronto quando", e uma seção de suspeitas não confirmadas.
- Acrescentei a restrição de não rodar exemplos contra o `fretes.db` real e duas suposições sobre o que conta como "quebra" e "segurança".

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
