**Tipo:** Escrever texto · **Modo:** normal · **Esforço:** padrão

```text
Escreva uma mensagem de Slack para o time avisando que o deploy de sexta foi adiado.

## Tarefa e escopo
Redija a mensagem em português, com tom direto e informal, como se escreve num canal de time no Slack. Ela precisa deixar claro, logo na primeira linha, que o deploy de sexta foi adiado.
Fora do escopo: enviar a mensagem, porque o pedido é só o texto.

## Restrições
- Não invente nova data, motivo nem responsável. Onde um desses couber, use os marcadores [nova data] e [motivo], para o usuário preencher.

## Pronto quando
- A mensagem tem até 60 palavras e diz que o deploy de sexta foi adiado.
- Nenhum fato que não está neste prompt aparece fora dos marcadores.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: a mensagem vai para o canal do time, e não para clientes ou outras áreas.
- confirme: entram os marcadores de nova data e motivo; se ainda não há nova data, a mensagem diz que ela será avisada depois.
- confirme: não há pedido de ação do time (ex.: congelar merges) nem menção como @here/@channel.

## Formato da resposta
O texto final, pronto para colar no Slack, com até 60 palavras, sem meta-comentário. Variantes só se pedidas.
```

**O que mudou:**
- Pus os marcadores [nova data] e [motivo] para o texto não inventar dados que o pedido não tem.
- Defini tom, tamanho (até 60 palavras) e público como suposições para você confirmar.
- Deixei claro que a tarefa é só escrever o texto. Ninguém envia nada.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
