**Tipo:** Analisar dados · **Modo:** normal · **Esforço:** padrão

```text
Calcule, por hora, a porcentagem das requisições de `logs/app.log` que passam de 1 segundo.

## Contexto
- `logs/app.log` tem 480 linhas. As linhas vistas seguem o formato:
  `2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114`
- A primeira linha é de 2026-11-09T08:00:36 e a última de 2026-11-09T19:39:29. Não foi conferido se o log inteiro está nesse formato.

## Insumos
Arquivos a ler: `logs/app.log`

## Tarefa e escopo
1. Confira o formato do arquivo inteiro. Conte e mostre exemplos das linhas que fogem do padrão (sem `dur_ms`, outro nível, outro endpoint ou status, timestamp diferente).
2. Agrupe as requisições pela hora do timestamp (data + hora, ex.: `2026-11-09 08h`). Para cada hora, calcule o total de requisições, quantas têm `dur_ms > 1000` e a porcentagem.
3. Calcule também o total do arquivo inteiro.
Fora do escopo: diagnosticar a causa da lentidão, porque o pedido é só a medição.

## Restrições
- Não altere `logs/app.log` nem os arquivos do projeto, porque a tarefa é só de leitura. Se for usar um script, rode-o de forma avulsa (one-liner ou arquivo temporário fora do repositório).
- Linhas sem `dur_ms` legível não entram no denominador. Informe quantas são.

## Pronto quando
- Toda linha do arquivo foi contada em alguma hora ou listada como descartada, e a soma de válidas + descartadas dá o total de linhas do arquivo.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "passa de 1 segundo" é `dur_ms > 1000` (exatamente 1000 ms não conta).
- confirme: a hora é a do timestamp do log, sem conversão de fuso.
- confirme: entram todas as requisições, de qualquer endpoint e status, não só `GET /fretes/calcular` com 200.
- confirme: horas sem nenhuma requisição aparecem na tabela com total 0, para a série ficar contínua.
Antes de assumir algo fora desta lista, investigue no arquivo.

## Formato da resposta
1. Achados principais com números (até 5; o primeiro responde à pergunta: % geral acima de 1 s e as horas com mais lentidão).
2. Tabela: hora | total | > 1 s | % > 1 s (uma linha por hora, mais uma linha de total).
3. Método: o filtro e o código ou comando usado.
4. Limitações dos dados (até 3), incluindo as linhas descartadas.
```

**O que mudou:**
- Acrescentei o caminho real (`logs/app.log`), o formato das linhas e o intervalo de horários que li no arquivo.
- Deixei explícitas, como suposições para você confirmar, o limite (`> 1000` ms), o fuso, os endpoints que entram e as horas vazias. Também pedi para conferir que nenhuma linha fica de fora da contagem.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
