# 44-skill

- pedido: `escreve o texto do aviso pros clientes dizendo q o frete vai subir mes q vem, so o texto, nao manda nada`
- exit: 0 · custo_usd: 0.0684

## Entrada

```
Escreva o texto de um aviso aos clientes informando que o valor do frete vai aumentar a partir do mês que vem.

## Contexto
Hoje é 22/12/2026, então "mês que vem" é janeiro de 2027.

## Tarefa e escopo
Escreva um aviso curto que diga:
- que o frete vai subir;
- a partir de quando o novo valor vale;
- o que o cliente pode fazer se tiver dúvidas.
Deixe marcadores entre colchetes para o que o pedido não informa, como [percentual ou novo valor], [data exata de início], [nome da empresa] e [canal de contato].
Fora do escopo: enviar, agendar ou publicar o aviso, porque o pedido é só o texto.

## Restrições
- Entregue apenas o texto. Não envie nada por e-mail, mensagem ou outro canal.
- Use português do Brasil, com tom cordial e direto.

## Pronto quando
- O texto diz o que muda, quando muda e onde tirar dúvidas, e todo dado que falta aparece como marcador entre colchetes.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: o canal é genérico, servindo para e-mail ou WhatsApp, e fica com até 120 palavras;
- confirme: o aviso não traz justificativa do aumento nem desconto ou compensação, porque o pedido não fala disso;
- confirme: a data de início é 1º de janeiro de 2027.

## Formato da resposta
O texto final, pronto para colar, com até 120 palavras, sem meta-comentário. Variantes só se pedidas.
```

## Resultado

### Resposta final

**Aviso: novo valor do frete**

Olá!

A partir de 1º de janeiro de 2027, o frete das compras na [nome da empresa] passará a ser [percentual ou novo valor].

Pedidos feitos até 31 de dezembro de 2026 seguem com o valor atual.

Se tiver qualquer dúvida, fale com a gente pelo [canal de contato]. Teremos prazer em ajudar.

Obrigado por comprar com a gente!

Equipe [nome da empresa]

### Arquivos alterados (diff)

```diff
(nenhum)
```
