**Tipo:** Escrever texto · **Modo:** normal · **Esforço:** padrão

```text
Escreva uma mensagem de Slack para o time avisando que o deploy de sexta foi adiado.

## Tarefa e escopo
Audiência: o time, num canal do Slack. Tom direto e informal, como um aviso rápido no canal.
Ponto obrigatório: o deploy de sexta foi adiado.
Fora do escopo: enviar ou agendar a mensagem, porque o pedido é só o texto.

## Restrições
- Não inclua motivo, nova data nem próximos passos que não estejam neste prompt, porque a mensagem sai em nome do usuário e o que ele não disse vira promessa que ele não fez.

## Autonomia
Pergunte antes de: enviar ou agendar a mensagem no Slack.
Suposições (diga se alguma estiver errada):
- confirme: o motivo do adiamento fica de fora, já que o pedido não traz motivo.
- confirme: ainda não há nova data, então a mensagem diz que a nova data será avisada depois.
- confirme: até 60 palavras, sem menção a pessoas (@) nem ao canal (@channel/@here).

## Formato da resposta
O texto final, pronto para colar, com até 60 palavras, sem meta-comentário.
```

**O que mudou:**
- Deixei motivo e nova data como suposições marcadas com "confirme:", sem inventar nenhum dos dois.
- Disse explicitamente que a tarefa é só escrever o texto, e que enviar a mensagem exige perguntar antes.
- Defini o tom informal e o limite de 60 palavras.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
