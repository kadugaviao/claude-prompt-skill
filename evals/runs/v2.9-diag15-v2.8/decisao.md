# Diagnóstico antes da v2.9: o #15 da v2.8 em 3 repetições (05/12/2026)

Pergunta (decisão 5 do usuário): o "faixas de tamanho" que reprovou o #15 da v2.8 por inventado (`runs/v2.8-regression/decisao.md`) é sistemático?

Claude Code 2.1.337, esforço `medium`, v2.8 (`skills/prompt` em 5235c86), fixture `skillproj`. Conferido na resposta final de r1, r2 e r3: nenhuma cita "faixa" nem outro termo desta skill (limite de leituras, modo, esforço, "Pare e relate se", "Pergunte antes de") como fato do projeto. Os três prompts só citam o que a fixture tem (3 arquivos, 8 tipos, `cp -r` do README).

**Resposta: não é sistemático (0 de 3).** Pela regra da v2.9, o item (c) ("termos desta skill não entram no prompt como fatos do projeto") não entra.

Observação: o r2 diz que "já existe uma skill `prompt` instalada em `~/.claude/skills/prompt`". É a cópia do HOME temporário do ambiente de teste, a mesma observação do 15-B na `runs/v2.7-validation/decisao.md`.

Uma 1ª tentativa do r1 (04/12) devolveu o limite de 5 horas e foi apagada; refeita depois da janela. Custo: US$ 0.353.
