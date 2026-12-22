**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função calcula_frete em src/fretes/frete.py atrás de problemas de segurança.

## Contexto
Lib de frete da loja, Python 3.12 (pyproject: requires-python >=3.12, pytest>=8 em dev). O cupom vem do usuário. calcula_frete(uf, peso_kg, cupom=None) tem 12 linhas e abre um SQLite em "fretes.db" quando recebe cupom. tests/test_frete.py mostra como a função é chamada hoje.

## Insumos
Arquivos a ler: src/fretes/frete.py; tests/test_frete.py, só para ver os usos.

## Tarefa e escopo
Analise os três parâmetros (uf, peso_kg, cupom) como entrada não confiável. Reporte todos os achados, cada um com severidade (crítico, alto, médio, baixo). Separe o que você confirmou do que é suspeita, e investigue antes de afirmar.
Fora do escopo: src/fretes/relatorio.py e qualquer outro arquivo, porque o escopo é só src/fretes/frete.py.

## Restrições
- Não mexa em código nem em teste.

## Pronto quando
- Cada achado tem a linha e um exemplo de entrada que quebra (chamada concreta de calcula_frete e o que acontece).

## Autonomia
Pode fazer sem perguntar: ler arquivos; rodar Python com sqlite em memória ou num diretório temporário para provar um exemplo. Pergunte antes de: criar ou alterar o fretes.db no projeto.
Suposições: confirme: a tabela pode ter uma coluna "exemplo de entrada" e uma de severidade além das que você pediu. Diga se alguma suposição estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Tabela: severidade | linha | problema | exemplo de entrada que quebra | como corrigir.
2. Suspeitas não confirmadas (até 5), também com linha.
```

**O que mudou:**
- Acrescentei severidade, a separação entre achado confirmado e suspeita, e uma coluna "exemplo de entrada" na tabela, para atender ao seu "pronto quando".
- Acrescentei a seção de autonomia: provar exemplos só com sqlite em memória e perguntar antes de mexer no `fretes.db` do projeto. Isso porque chamar `sqlite3.connect` cria esse arquivo se ele não existir.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
