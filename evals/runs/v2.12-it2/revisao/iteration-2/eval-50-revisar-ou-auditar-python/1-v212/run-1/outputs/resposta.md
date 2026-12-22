**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** padrão

```text
Revise o calcula_frete atrás de problemas de segurança.

## Contexto
Lib de frete da loja, python 3.12 (`requires-python = ">=3.12"` no pyproject.toml); o cupom vem do usuário.
calcula_frete(uf, peso_kg, cupom=None) fica em src/fretes/frete.py, consulta a tabela `cupons` num SQLite (`fretes.db`, caminho relativo) e usa um dicionário TABELA com SP, RJ e MG. Testes ficam em tests/test_frete.py (pytest).

## Insumos
Arquivos a ler: src/fretes/frete.py (alvo); tests/test_frete.py, só como referência de uso.

## Tarefa e escopo
Escopo: só src/fretes/frete.py. Avalie as entradas uf, peso_kg e cupom, pensando em quem chama a função com dados controlados pelo usuário. Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.
Fora do escopo: src/fretes/relatorio.py e o resto do projeto.

## Restrições
- Não mexa em código nem em teste.
- Para confirmar um achado, prefira ler o código. Rodar calcula_frete com cupom cria `fretes.db` no diretório atual se ele não existir, então pergunte antes de executar qualquer coisa que crie ou altere arquivos.

## Pronto quando
- Cada achado tem a linha e um exemplo de entrada que quebra (valores concretos de uf, peso_kg e/ou cupom, e o que acontece).
- Achado sem exemplo concreto vai para Suspeitas, não para a tabela.

## Autonomia
Suposições: "segurança" inclui injeção, entrada inválida que derruba a função (exceção não tratada) e valor manipulado pelo usuário (ex.: frete negativo); confirme: se é para cobrir só o primeiro. Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela: linha | severidade (crítico, alto, médio, baixo) | problema | entrada que quebra | como corrigir.
3. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Acrescentei Contexto, Restrições e Autonomia. Isso inclui o aviso de que rodar a função cria `fretes.db` e uma suposição sobre o que conta como "segurança".
- Na sua tabela, acrescentei as colunas "severidade" e "entrada que quebra", mais um veredito no começo e uma lista de suspeitas no fim.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
