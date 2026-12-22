**Tipo:** Escrever texto · **Modo:** normal · **Esforço:** padrão

```text
Escreva uma mensagem para o time no Slack avisando que o deploy de sexta foi adiado.

## Tarefa e escopo
Audiência: o time. Canal: Slack, em tom direto e informal de chat.
Ponto obrigatório: o deploy de sexta foi adiado.
Use marcadores entre colchetes para o que o usuário ainda precisa preencher, como [nova data] e [motivo].
Fora do escopo: enviar a mensagem no Slack, porque a tarefa é só escrever o texto.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: a mensagem vai para um canal do time, não para uma DM, e tem até 60 palavras.
- confirme: a nova data e o motivo não foram informados, então ficam como [nova data] e [motivo]. Preencha os dois ou diga para tirar.
- confirme: a mensagem só avisa, sem pedir desculpas e sem pedir nenhuma ação ao time. Se o time precisar fazer algo, diga o quê.

## Formato da resposta
O texto final, pronto para colar no Slack, com até 60 palavras, sem meta-comentário. Variantes só se pedidas.
```

**O que mudou:**
- Agora o prompt diz quem lê, em que canal e o tamanho da mensagem.
- Enviar a mensagem ficou fora do escopo: o prompt só pede o texto.
- A nova data e o motivo não estavam no seu pedido, então entraram como espaços para preencher, que você confirma em Suposições.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
