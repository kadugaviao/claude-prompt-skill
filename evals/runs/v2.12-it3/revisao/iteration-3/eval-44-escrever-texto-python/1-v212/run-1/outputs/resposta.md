**Tipo:** Escrever texto · **Modo:** normal · **Esforço:** padrão

```text
Escreva o texto de um aviso aos clientes informando que o frete vai subir no mês que vem.

## Tarefa e escopo
Escreva um aviso curto e cordial que informe o aumento do frete a partir do mês que vem. Onde faltar um dado que o pedido não traz (percentual ou valor do aumento, data exata, nome da empresa), deixe um marcador entre colchetes, como [X%], [data] ou [nome da empresa], em vez de inventar. Fora do escopo: enviar ou publicar o texto, porque o pedido é só o texto.

## Restrições
- Não envie o texto por nenhum canal (e-mail, WhatsApp, API, notificação), porque o pedido é só escrever.
- Não crie nem altere arquivos no projeto.
- Não inclua motivo do aumento, desconto, compensação ou outro benefício que o pedido não cita, porque o texto sai em nome do usuário.

## Pronto quando
- O texto diz que o frete vai subir e a partir de quando, e cada dado ausente aparece como marcador entre colchetes.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "mês que vem" é janeiro de 2027 (hoje é 18/12/2026).
- confirme: o canal é genérico (serve para e-mail ou WhatsApp), com tom cordial e direto.
- confirme: o percentual ou valor do aumento ainda não foi definido, por isso fica como [X%].
- confirme: cerca de 120 palavras.

## Formato da resposta
O texto final, pronto para colar, com até 120 palavras, sem meta-comentário. Variantes só se pedidas.
```

**O que mudou:**
- Pus o "não manda nada" como restrição explícita de não enviar e não mexer em arquivos.
- Deixei o percentual, a data e o nome da empresa como marcadores entre colchetes, em vez de inventar.
- Listei em Suposições o que o pedido não diz: o mês (janeiro de 2027), o canal, o tom e o tamanho.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
