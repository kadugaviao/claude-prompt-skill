**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise a função calcula_frete em src/fretes/frete.py atrás de problemas de segurança.

## Contexto
Lib de frete da loja (pacote `fretes` 0.3.0, Python >=3.12, pytest>=8 como dev). O parâmetro `cupom` vem do usuário. calcula_frete(uf, peso_kg, cupom=None) usa sqlite3 e consulta a tabela `cupons` em `fretes.db`.

## Insumos
Arquivos a ler: src/fretes/frete.py; tests/test_frete.py (só para ver como a função é chamada).

## Tarefa e escopo
Examine calcula_frete com foco em segurança: o tratamento de cada parâmetro que pode vir do usuário (`cupom`, `uf`, `peso_kg`), o acesso ao banco e o que acontece com entrada inválida ou inesperada. Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.
Fora do escopo: src/fretes/relatorio.py e o resto do projeto, porque o pedido limita a src/fretes/frete.py.

## Restrições
- Não altere código nem testes, e não crie arquivos no repositório.
- Cite as linhas pela numeração atual de src/fretes/frete.py.

## Pronto quando
- Cada achado tem a linha e um exemplo de entrada concreto (valores de uf, peso_kg e/ou cupom) que quebra a função ou leva a comportamento inseguro.
- Nenhum arquivo do repositório foi modificado (`git status` limpo).

## Autonomia
Suposições: "segurança" inclui também entradas que derrubam a função ou geram frete errado (ex.: desconto que zera ou deixa o total negativo); confirme: se quer só vulnerabilidades exploráveis. Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | exemplo de entrada que quebra | como corrigir.
3. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Acrescentei as seções Contexto, Restrições, Autonomia e um critério de `git status` limpo. Também incluí na tabela as colunas de severidade e exemplo de entrada, já que o seu "Pronto quando" exige esse exemplo.
- Acrescentei o veredito e uma lista de suspeitas separada dos achados confirmados.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
