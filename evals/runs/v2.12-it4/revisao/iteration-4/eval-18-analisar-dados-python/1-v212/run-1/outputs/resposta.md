**Tipo:** Analisar dados · **Modo:** normal · **Esforço:** padrão

```text
Calcule, para cada hora coberta por `logs/app.log`, qual a porcentagem das requisições que passa de 1 segundo.

## Contexto
- `logs/app.log` tem 480 linhas, todas de 2026-11-09, entre 08:00 e 19:39.
- Formato das linhas vistas: `2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114` (timestamp ISO sem fuso, nível, método, rota, `status=`, `dur_ms=`).
- Só o começo e o fim do arquivo foram lidos. Pode haver linhas em outro formato, de outros níveis ou rotas, ou sem `dur_ms`.

## Insumos
Arquivos a ler: `logs/app.log`

## Tarefa e escopo
1. Confira o formato de todas as linhas: níveis, rotas, status e linhas sem `dur_ms` ou fora do padrão. Diga quantas há de cada.
2. Agrupe as requisições por hora cheia, pelo timestamp da linha, e calcule em cada hora: total de requisições, quantas têm `dur_ms > 1000` e a porcentagem.
3. Calcule também o total do arquivo.
Use um script descartável (Python ou awk) e não o salve no projeto.
Fora do escopo: investigar a causa da lentidão e mudar código em `src/`.

## Restrições
- Não altere `logs/app.log` nem outros arquivos do projeto, porque a tarefa é só de leitura.

## Pronto quando
- Cada hora presente no log tem uma linha na tabela, e a soma dos totais por hora bate com o número de linhas válidas contado no passo 1.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "passa de 1 segundo" é `dur_ms > 1000` (exatamente 1000 não conta).
- confirme: todas as linhas com `dur_ms` contam como requisição, inclusive as com erro (status 4xx/5xx), e a porcentagem também sai por rota caso haja mais de uma.
- confirme: as linhas sem `dur_ms` ficam de fora do cálculo e são contadas à parte.
- confirme: a hora é a do timestamp como está no log, sem converter fuso.
Antes de assumir algo fora desta lista, investigue no arquivo.

## Formato da resposta
1. Achados principais com números (até 5; o primeiro diz a % geral acima de 1 s e as horas com a maior %).
2. Tabela: hora | total | > 1 s | % > 1 s.
3. Método: o script ou os comandos usados e os filtros aplicados.
4. Limitações dos dados (até 3, ex.: linhas descartadas, horas com poucas requisições).
```

**O que mudou:**
- Acrescentei o caminho real (`logs/app.log`), o formato das linhas e o período coberto, que vi nas leituras.
- Deixei em Suposições, para você confirmar, o que "passa de 1 segundo" quer dizer (`> 1000 ms`) e o que fazer com linhas fora do padrão ou com erro.
- Pus um critério de pronto para conferir: a soma dos totais por hora tem que bater com o número de linhas.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
