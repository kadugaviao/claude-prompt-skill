**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função calcula_frete em src/fretes/frete.py atrás de problemas de segurança.

## Contexto
Lib de frete da loja, python 3.12 (pyproject.toml: requires-python >= 3.12, pacote `fretes` 0.3.0). O cupom vem do usuário. O arquivo tem 13 linhas: a tabela TABELA, a função calcula_frete(uf, peso_kg, cupom=None) e um acesso a sqlite3 ("fretes.db"). Os testes ficam em tests/test_frete.py (pytest).

## Insumos
Arquivos a ler: src/fretes/frete.py

## Tarefa e escopo
Escopo: só src/fretes/frete.py, não mexe em código nem em teste. Fora do escopo: src/fretes/relatorio.py e logs/, porque o pedido cobre só o frete.py.
Critérios: injeção, validação de entrada, tratamento de erros e exceções, gestão de recursos (conexão), abuso de regra de negócio (ex.: valores que geram frete negativo ou zerado).

## Restrições
- Não altere código nem teste nem crie arquivos no repositório, porque a tarefa é só de leitura.
- Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.

## Pronto quando
- Cada achado tiver a linha e um exemplo de entrada que quebra (valores concretos de uf, peso_kg ou cupom) e o efeito obtido.

## Autonomia
Suposições: confirme: uf e peso_kg também podem vir do usuário, então são tratados como entrada não confiável; confirme: os exemplos de entrada podem ser descritos sem executar a função, já que ela abre "fretes.db" no diretório atual (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | entrada que quebra | como corrigir.
3. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Acrescentei critérios de revisão, uma coluna de severidade, uma coluna "entrada que quebra" (para cumprir o seu "pronto quando"), o veredito e a seção de suspeitas.
- Acrescentei Contexto, Restrições e Suposições com base no `pyproject.toml` e no arquivo, que tem 13 linhas.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
