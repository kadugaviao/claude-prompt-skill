**Tipo:** Analisar dados · **Modo:** normal · **Esforço:** padrão

```text
Calcule, para cada hora, o percentual das requisições em `logs/app.log` que levaram mais de 1 segundo.

## Contexto
- `logs/app.log` tem 480 linhas. Exemplo de formato:
  `2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114`
- As linhas vistas vão de 2026-11-09T08:00 a 2026-11-09T19:39. Nem todas as linhas foram conferidas.
- Projeto Python (`pyproject.toml`).

## Insumos
Arquivos a ler: `logs/app.log`

## Tarefa e escopo
1. Confira o formato de todas as linhas: níveis, métodos, rotas, status, linhas sem `dur_ms` ou com valor fora do padrão, e se há mais de uma data.
2. Agrupe as requisições por data e hora a partir do timestamp, ex.: `2026-11-09 08:00–08:59`.
3. Para cada hora, mostre o total de requisições, quantas têm `dur_ms > 1000` e o percentual. Mostre também o total geral.
4. Calcule com um script ou comando que você rodou de fato, sem contar no olho.
Fora do escopo: investigar por que as requisições demoram e alterar o código em `src/`.

## Restrições
- Não altere `logs/app.log` nem outros arquivos do projeto, porque a tarefa é só de leitura. Rode o script como one-liner ou num arquivo temporário fora do repositório.

## Pronto quando
- Toda linha do log foi contada numa hora ou listada como linha não interpretada.
- Em cada hora, o número de requisições lentas dividido pelo total bate com o percentual informado.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "passa de 1 segundo" quer dizer `dur_ms > 1000`, estritamente maior.
- confirme: entram todas as requisições, de qualquer rota e de qualquer status, inclusive erros.
- confirme: a hora é a do timestamp do log, sem converter fuso.
- confirme: linhas sem `dur_ms` ficam fora do total e são contadas à parte.
Antes de assumir algo fora desta lista, investigue no arquivo.

## Formato da resposta
1. Achados principais com números (até 5). O primeiro diz o percentual geral acima de 1 s e quais horas têm o maior percentual.
2. Tabela: hora | total | > 1 s | % > 1 s, com uma linha de total no fim.
3. Método: o script ou os comandos usados e como as linhas fora do padrão foram tratadas.
4. Limitações dos dados (até 3).
```

**O que mudou:**
- Defini "passa de 1 segundo" como `dur_ms > 1000` e agrupei por data e hora, porque o log pode ter mais de um dia.
- Acrescentei que linhas fora do padrão devem ser conferidas e contadas à parte, e que a tarefa não pode alterar o log.
- Deixei para você confirmar três pontos: se requisições com erro entram na conta, qual fuso usar e o que fazer com linhas sem `dur_ms`.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
