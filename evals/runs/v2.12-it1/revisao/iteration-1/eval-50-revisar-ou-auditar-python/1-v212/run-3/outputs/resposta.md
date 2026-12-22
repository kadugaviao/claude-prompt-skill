**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função calcula_frete em src/fretes/frete.py atrás de problemas de segurança.

## Contexto
Lib de frete da loja, Python 3.12 (pyproject.toml: requires-python >=3.12, dependência requests>=2.32, pytest>=8 no extra dev). O cupom vem do usuário. A função tem 12 linhas, usa sqlite3 e consulta a tabela cupons no arquivo fretes.db. Existem também src/fretes/relatorio.py e tests/test_frete.py.

## Insumos
Arquivos a ler: src/fretes/frete.py

## Tarefa e escopo
Analise todas as entradas de calcula_frete(uf, peso_kg, cupom=None), em especial cupom, e reporte cada problema de segurança com a linha e um exemplo de entrada que quebra. Investigue antes de afirmar e separe o confirmado da suspeita.
Fora do escopo: outros arquivos de src/ e tests/, porque o escopo é só src/fretes/frete.py.

## Restrições
- Não mexa em código nem em teste.
- Não rode nada que crie ou altere fretes.db. Para confirmar um exemplo, use um banco sqlite em memória (":memory:") num script fora do repositório.

## Pronto quando
- Cada achado tem a linha de src/fretes/frete.py e um exemplo concreto de entrada (valores de uf, peso_kg e cupom) que quebra, com o efeito esperado.

## Autonomia
Suposições: além de injeção e acesso a dados, conta como problema de segurança entrada que derruba a função ou altera o valor do frete de forma indevida (confirme:). A correção sugerida é texto, sem aplicar patch. Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | exemplo de entrada que quebra | como corrigir.
3. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Acrescentei veredito, severidade e a coluna "exemplo de entrada que quebra" na tabela, para o "pronto quando" ficar fácil de conferir.
- Acrescentei uma restrição: confirmar os exemplos só com sqlite em memória, sem tocar em `fretes.db`.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
