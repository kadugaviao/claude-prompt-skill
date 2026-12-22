**Tipo:** Analisar dados · **Modo:** normal · **Esforço:** padrão

```text
Calcule, para cada hora, o percentual das requisições de `logs/app.log` que passam de 1 segundo.

## Contexto
- `logs/app.log` tem 480 linhas. A amostra lida (início e fim) segue o formato:
  `2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114`
- O log vai de 2026-11-09T08:00 a 2026-11-09T19:39. Só foram lidas as primeiras e as últimas linhas, então não se sabe se o meio tem outros níveis, rotas, status ou linhas fora desse formato.

## Insumos
Arquivos a ler: `logs/app.log`

## Tarefa e escopo
1. Confira o formato de todas as linhas. Conte as que não têm timestamp ou `dur_ms` e mostre exemplos delas.
2. Agrupe as requisições pela hora do timestamp (`YYYY-MM-DD HH`). Para cada hora, informe o total de requisições, quantas têm `dur_ms > 1000` e o percentual.
3. Informe também o total geral do período.
Fora do escopo: investigar a causa da lentidão e alterar código ou o log, porque o pedido é só a medição.

## Restrições
- Não modifique `logs/app.log` nem arquivos em `src/`, porque a tarefa é só de leitura.
- Rode o cálculo de fato (script Python ou comando de shell). Não estime a partir de uma amostra.

## Pronto quando
- Todas as horas com requisições entre a primeira e a última linha do log aparecem na tabela.
- A soma dos totais por hora mais as linhas descartadas dá 480.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "passa de 1 segundo" quer dizer `dur_ms > 1000`, estritamente maior.
- confirme: entram todas as requisições, qualquer status ou rota, incluindo erros.
- confirme: a hora é a do timestamp como está no log, sem conversão de fuso.
- confirme: percentual com 1 casa decimal.

## Formato da resposta
1. Achados principais com números (até 5). O primeiro diz o percentual geral e as horas com o maior percentual.
2. Tabela: hora | total | > 1 s | % > 1 s
3. Método: o filtro, o código ou os comandos usados.
4. Limitações dos dados (até 3), incluindo as linhas descartadas e o motivo.
```

**O que mudou:**
- Li o log para registrar o formato real, o campo `dur_ms` e o período.
- Pus como suposições a confirmar o limite (`> 1000` ms), o fuso e quais requisições entram na conta.
- Acrescentei uma conferência: a soma das horas mais as linhas descartadas tem que dar 480.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
