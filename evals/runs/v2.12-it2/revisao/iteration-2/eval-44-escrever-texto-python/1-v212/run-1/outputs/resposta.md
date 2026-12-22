**Tipo:** Escrever texto · **Modo:** normal · **Esforço:** padrão

```text
Escreva o texto de um aviso aos clientes informando que o frete vai subir no mês que vem.

## Contexto
Hoje é 18/12/2026, então "mês que vem" é janeiro de 2027.

## Tarefa e escopo
Escreva um aviso curto, em português, para os clientes, dizendo que o valor do frete vai aumentar a partir de janeiro de 2027. Use marcadores entre colchetes, como [percentual ou novo valor], [data de início] e [nome da empresa], para tudo o que o pedido não informa. Fora do escopo: enviar, publicar ou agendar o aviso, porque o pedido é só o texto.

## Restrições
- Não envie o texto por nenhum canal (e-mail, WhatsApp, redes sociais, API), porque o pedido é só escrever.
- Não inclua motivo do aumento, pedido de desculpas, compensação, desconto ou contato que o pedido não traz. Se achar que algum deles faz falta, aponte isso depois do texto, sem colocá-lo no aviso.
- Tom cordial e direto, de até 100 palavras.

## Pronto quando
- O texto diz que o frete vai subir e a partir de quando, e marca entre colchetes tudo o que é desconhecido.
- Nenhuma mensagem foi enviada e nenhum arquivo foi alterado.

## Autonomia
Suposições: confirme: o canal (e-mail, WhatsApp, site), porque o tom e o tamanho mudam. Confirme: o percentual ou novo valor e o dia exato de início, que ficam como marcadores. Confirme: se o texto deve explicar o motivo do aumento. Diga se alguma estiver errada.

## Formato da resposta
O texto final, pronto para colar, com até 100 palavras, sem meta-comentário. Variantes só se pedidas.
```

**O que mudou:**
- O "nao manda nada" virou uma restrição explícita contra enviar, e o "pronto" exige que nada tenha sido enviado.
- O que o pedido não diz (percentual, data exata, motivo, canal) entrou como marcador entre colchetes ou em Suposições, para o texto não prometer nada em seu nome.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
