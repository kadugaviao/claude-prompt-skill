**Tipo:** Escrever texto · **Modo:** normal · **Esforço:** padrão

```text
Escreva o texto de um aviso aos clientes informando que o valor do frete vai aumentar no mês que vem.

## Tarefa e escopo
Escreva só o texto do aviso, pronto para colar. Fora do escopo: enviar, publicar ou agendar o aviso por qualquer canal, porque o pedido é só o texto.

## Restrições
- Onde faltar um dado (nome da empresa, data exata, percentual ou valor do reajuste, canal de contato), use um marcador entre colchetes, como [NOME DA EMPRESA], [DATA] ou [X%]. Não invente valores.
- Tom cordial e direto, sem jargão.

## Pronto quando
- O texto diz que o frete vai aumentar, a partir de quando, e onde o cliente tira dúvidas.
- Todo dado não informado aparece como marcador entre colchetes.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: "mês que vem" é janeiro de 2027 (hoje é 22/12/2026).
- confirme: o canal é genérico (e-mail ou aviso no site), com até 120 palavras.
- confirme: o aviso explica o motivo do reajuste de forma genérica (custos de transporte) e agradece a compreensão. Sem desconto nem compensação.

## Formato da resposta
O texto final, pronto para colar, com até 120 palavras, sem meta-comentário. Variantes só se pedidas.
```

**O que mudou:**
- "Não manda nada" virou um item de "Fora do escopo": o executor só escreve o texto, não envia.
- Os dados que faltam (percentual, data exata, empresa) ficam como marcadores entre colchetes, em vez de valores inventados.
- Canal, tamanho, motivo do reajuste e "janeiro de 2027" foram para Suposições, para você confirmar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
