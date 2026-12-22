**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função calcula_frete em src/fretes/frete.py atrás de problemas de segurança.

## Contexto
Lib de frete da loja, Python 3.12 (pyproject.toml: requires-python >=3.12, pytest>=8 em dev). O cupom vem do usuário. calcula_frete(uf, peso_kg, cupom=None) usa o dicionário TABELA e, quando há cupom, consulta a tabela cupons em um SQLite aberto com sqlite3.connect("fretes.db"). O fretes.db não está versionado no repositório.

## Insumos
Arquivos a ler: src/fretes/frete.py

## Tarefa e escopo
Analise cada linha de calcula_frete e, para cada problema, dê a linha, um exemplo concreto de entrada que quebra e a correção. Investigue antes de afirmar; separe o que foi confirmado do que é suspeita.
Fora do escopo: src/fretes/relatorio.py, tests/ e qualquer outro arquivo, porque o escopo é só src/fretes/frete.py.

## Restrições
- Não altere código nem testes, porque a tarefa é só de leitura.
- Se rodar Python para confirmar um exemplo, faça isso num diretório temporário fora do repositório, porque sqlite3.connect("fretes.db") cria o arquivo no diretório atual.

## Pronto quando
- Cada achado tem a linha e um exemplo de entrada que quebra (valores de uf, peso_kg e/ou cupom) e diz o que acontece com ele.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "segurança" inclui também entradas que geram exceção ou valor de frete errado (ex.: negativo), não só acesso indevido a dados.
- confirme: uf e peso_kg também podem vir do usuário, não só o cupom.
- confirme: o esquema da tabela cupons é só o que o código mostra (coluna codigo e desconto).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | exemplo de entrada que quebra | como corrigir.
2. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Na tabela, entraram as colunas "severidade" e "exemplo de entrada que quebra" (exigido no seu "Pronto quando"), além de uma seção de suspeitas não confirmadas.
- Entraram os fatos do código (consulta ao `fretes.db`, que não está versionado), um aviso para não criar o arquivo no repositório ao testar e suposições sobre o alcance de "segurança" e as outras entradas.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
