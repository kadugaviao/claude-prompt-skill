**Tipo:** Analisar dados · **Modo:** normal · **Esforço:** padrão

```text
Calcule, por hora, o percentual de requisições em `logs/app.log` que passam de 1 segundo.

## Contexto
- `logs/app.log` tem 480 linhas. O formato das linhas lidas é:
  `2026-11-09T08:00:36 INFO GET /fretes/calcular status=200 dur_ms=114`
- O trecho lido vai de 2026-11-09T08:00 a 2026-11-09T19:39. Não sei se há outros dias nem se todas as linhas seguem esse formato.

## Insumos
Arquivos a ler: `logs/app.log`

## Tarefa e escopo
1. Confira se todas as linhas seguem o formato acima. Conte as que não seguem e mostre até 5 exemplos.
2. Agrupe as requisições pela hora do timestamp (data + hora, ex.: `2026-11-09 08h`). Para cada hora, conte o total, as requisições com `dur_ms > 1000` e o percentual.
3. Calcule também o total geral do arquivo.
4. Faça o cálculo com um script Python ou com comandos de shell, rodados de fato. Não estime os números lendo o log.
Fora do escopo: investigar por que as requisições demoram e mexer em `src/`, porque o pedido é só a medição.

## Restrições
- Não altere `logs/app.log` nem o código do projeto, porque a tarefa é só de leitura. Se precisar de um script, rode-o inline ou num arquivo temporário fora do repositório.

## Pronto quando
- Cada hora com requisições aparece na tabela, e a soma dos totais por hora mais as linhas descartadas dá 480.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "passa de 1 segundo" quer dizer `dur_ms > 1000` (exatamente 1000 ms não conta).
- confirme: "por hora" quer dizer cada hora de cada data, separadas. Se o log tiver vários dias e você preferir juntar a mesma hora de dias diferentes (todas as 08h juntas), diga.
- confirme: entram todas as requisições, de qualquer endpoint e status, inclusive as de erro.

## Formato da resposta
1. Achados principais com números (até 5). O primeiro responde à pergunta: o percentual geral acima de 1 s e as horas com o maior percentual.
2. Tabela: hora | total | > 1 s | % > 1 s, em ordem cronológica.
3. Método: o filtro e o código ou comando usado.
4. Limitações dos dados (até 3), por exemplo linhas descartadas ou horas com poucas requisições.
```

**O que mudou:**
- Acrescentei o caminho real (`logs/app.log`), o formato da linha e o campo `dur_ms`, tirados de uma amostra do arquivo. Deixei para o executor conferir se há linhas fora desse formato, porque uma leitura minha não foi autorizada.
- Escrevi "passa de 1 s" como `dur_ms > 1000` e "por hora" como data + hora, as duas marcadas em Suposições para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
