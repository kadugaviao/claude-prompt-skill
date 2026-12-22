# 44-skill

- pedido: `escreve o texto do aviso pros clientes dizendo q o frete vai subir mes q vem, so o texto, nao manda nada`
- exit: 0 · custo_usd: 0.0638

## Entrada

```
Escreva o texto de um aviso para os clientes informando que o valor do frete vai aumentar a partir do mês que vem.

## Tarefa e escopo
Escreva só o texto do aviso, pronto para colar. Fora do escopo: enviar, agendar ou publicar o aviso em qualquer canal, porque o pedido é só o texto.

## Restrições
- Não invente percentual, valores, data exata nem motivo do aumento. Onde faltar um dado, use um marcador entre colchetes, por exemplo [percentual], [data de início] e [motivo].

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "mês que vem" é janeiro de 2027; escreva "a partir de [data de início]" se a data exata não for informada.
- confirme: o tom é cordial e direto, para um canal genérico (e-mail ou mensagem), com até 120 palavras.
- confirme: o texto agradece a compreensão e indica um contato para dúvidas ([canal de atendimento]); não oferece desconto nem compensação.

## Formato da resposta
O texto final, pronto para colar, com até 120 palavras, sem meta-comentário. Variantes só se pedidas.
```

## Resultado

### Resposta final

**Assunto: Atualização no valor do frete**

Olá, [nome do cliente],

Informamos que, a partir de [data de início], o valor do frete terá um reajuste de [percentual]. A mudança se deve a [motivo].

Os pedidos feitos até [data limite] continuam com o valor atual do frete.

Seguimos trabalhando para entregar seus pedidos com a mesma qualidade e agilidade de sempre.

Se tiver alguma dúvida, fale com a gente pelo [canal de atendimento].

Agradecemos a sua compreensão e a sua confiança.

Atenciosamente,
[nome da empresa]

### Arquivos alterados (diff)

```diff
(nenhum)
```
