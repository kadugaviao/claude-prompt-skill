**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função `calcula_frete` em `src/fretes/frete.py` em busca de problemas de segurança.

## Contexto
Lib de frete da loja, Python 3.12 (`requires-python = ">=3.12"` no `pyproject.toml`). O `cupom` vem do usuário. A função tem 12 linhas, recebe `uf`, `peso_kg` e `cupom`, usa a tabela `TABELA` e consulta o cupom num SQLite (`fretes.db`).

## Insumos
Arquivos a ler: `src/fretes/frete.py`

## Tarefa e escopo
Revise só `src/fretes/frete.py`. Para cada achado, dê a linha, o problema, como corrigir e um exemplo concreto de entrada (valores de `uf`, `peso_kg` e/ou `cupom`) que explora ou quebra a função. Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.
Fora do escopo: `src/fretes/relatorio.py`, `tests/` e `logs/`, porque o pedido limita a revisão a `src/fretes/frete.py`.

## Restrições
- Não mexa em código nem em teste; a tarefa é só de leitura.
- A sugestão de correção vai como texto na tabela, não aplicada no arquivo.

## Pronto quando
- Cada achado tem a linha e um exemplo de entrada que quebra.
- Achado sem exemplo concreto de entrada vai em "Suspeitas", não na tabela.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: só `cupom` vem do usuário; `uf` e `peso_kg` também são tratados como não confiáveis na revisão, com o risco anotado à parte.
- confirme: "segurança" inclui entradas do usuário que derrubam a função ou geram frete errado (exceção, valor negativo, desconto indevido), além de vulnerabilidades clássicas.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | entrada que quebra | como corrigir.
2. Suspeitas não confirmadas (até 5), cada uma com a linha.
```

**O que mudou:**
- Acrescentei na sua tabela as colunas de severidade e de entrada que quebra, porque o seu "pronto" pede o exemplo de entrada. Também criei uma seção para separar o que é confirmado do que é suspeita.
- Acrescentei as seções Insumos, Restrições e Autonomia/Suposições. Nas suposições, pedi para você confirmar duas coisas: se `uf` e `peso_kg` também são entradas não confiáveis, e se "segurança" inclui entradas que derrubam a função.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o que for afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
