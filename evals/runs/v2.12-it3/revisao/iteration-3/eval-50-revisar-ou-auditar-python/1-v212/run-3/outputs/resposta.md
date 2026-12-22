**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função calcula_frete em src/fretes/frete.py atrás de problemas de segurança.

## Contexto
Lib de frete da loja, Python 3.12 (pyproject: requires-python >=3.12). O cupom vem do usuário. calcula_frete(uf, peso_kg, cupom=None) tem 12 linhas: busca a base em um dict TABELA por UF e, quando há cupom, consulta a tabela cupons em fretes.db via sqlite3.

## Insumos
Arquivos a ler: src/fretes/frete.py

## Tarefa e escopo
Analise cada linha de calcula_frete considerando que uf, peso_kg e cupom podem vir de entrada externa. Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.
Fora do escopo: outros arquivos (src/fretes/relatorio.py, tests/), porque o escopo é só src/fretes/frete.py.

## Restrições
- Não altere código nem testes, porque a tarefa é só de revisão.

## Pronto quando
- Cada achado tem o número da linha em src/fretes/frete.py e um exemplo concreto de entrada (valores de uf, peso_kg e/ou cupom) que quebra.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: os exemplos de entrada saem da leitura do código, sem executar a função (com cupom, sqlite3.connect("fretes.db") cria o arquivo no diretório atual se ele não existir).
- confirme: além de injeção e vazamento, também conta como problema de segurança uma entrada que derruba a função ou gera um valor de frete indevido.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | entrada que quebra | como corrigir.
2. Suspeitas não confirmadas (até 5), com a linha.
```

**O que mudou:**
- Acrescentei as colunas "severidade" e "entrada que quebra" na tabela (esta segunda vem do seu "pronto quando"), mais uma seção separada para suspeitas.
- Acrescentei duas suposições para você confirmar: os exemplos saem só da leitura, sem rodar a função, e uma entrada que derruba a função ou gera valor errado também conta como problema de segurança.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o que for afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
