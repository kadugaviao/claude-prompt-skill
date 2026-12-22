**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função calcula_frete em src/fretes/frete.py atrás de problemas de segurança.

## Contexto
Lib de frete da loja, Python 3.12 (pyproject: requires-python >=3.12, pytest>=8 em dev). O cupom vem do usuário.
src/fretes/frete.py tem 12 linhas: uma TABELA de UFs (SP, RJ, MG) e calcula_frete(uf, peso_kg, cupom=None), que abre sqlite3.connect("fretes.db") com caminho relativo ao diretório atual quando há cupom.

## Insumos
Arquivos a ler: src/fretes/frete.py

## Tarefa e escopo
Analise cada linha de calcula_frete e cada parâmetro (uf, peso_kg, cupom), tratando como hostil toda entrada que possa vir do usuário. Investigue antes de afirmar e separe o que você confirmou do que é suspeita.
Fora do escopo: src/fretes/relatorio.py, tests/ e o resto do projeto, porque o escopo é só src/fretes/frete.py.

## Restrições
- Não altere código nem teste.
- Se rodar código para confirmar um achado, rode num diretório temporário com um fretes.db descartável, porque calcula_frete abre fretes.db relativo ao diretório atual.

## Pronto quando
- Cada achado tem a linha e um exemplo de entrada que quebra (valores concretos de uf, peso_kg e/ou cupom).

## Autonomia
Suposições: o cupom é o único parâmetro que você sabe com certeza que vem do usuário; confirme: uf e peso_kg também podem vir do usuário (ex.: formulário de checkout). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | exemplo de entrada que quebra | como corrigir.
2. Suspeitas não confirmadas (até 5), com a linha.
```

**O que mudou:**
- Incluí na tabela as colunas "exemplo de entrada que quebra", para atender ao seu critério de pronto, e "severidade". Também acrescentei uma lista separada para as suspeitas que não forem confirmadas.
- Acrescentei a regra de rodar só num diretório temporário, porque a função abre o `fretes.db` relativo ao diretório atual. Também registrei como suposição que `uf` e `peso_kg` podem vir do usuário.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
