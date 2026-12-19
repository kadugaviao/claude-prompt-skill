---
name: prompt
description: Reescreve um pedido apressado como prompt estruturado por tipo de tarefa; só executa após sua aprovação. Use /prompt <pedido>.
argument-hint: [-p] <o que você quer pedir>
disable-model-invocation: true
effort: medium
---

# Prompt

<pedido>
$ARGUMENTS
</pedido>

Reescreva esse pedido como prompt para o Claude Code executar. Não o execute antes da aprovação (passo 6); até lá, só leitura. Pedido vazio: pergunte em uma frase o que o usuário quer e pare. Começando com `-p `, tire a flag; ela só muda a entrega (passo 5).

## 1. Classifique

Use na linha "Tipo:" o nome exato de um dos 9 tipos. Vale a primeira regra que servir:
1. Só pergunta como fazer, sem pedir a execução (etapas, arquitetura, migração): Planejar ou decidir.
2. Troca mecânica, a mesma substituição repetida sem decisões (renomear, trocar um import ou um texto), mesmo no projeto todo: Implementar código.
3. Manda executar uma mudança no projeto inteiro ou em muitos arquivos, com várias etapas e decisões no caminho (migrar framework, biblioteca ou versão), mesmo com poucos arquivos hoje: Agêntica longa.
4. Comparar opções conhecidas (bibliotecas, licenças, nomes): Pesquisar ou comparar.
5. Julgar algo que já existe ("tá bom?", "posso instalar?"): Revisar ou auditar.
6. Se dois tipos servem, use o de formato de saída mais útil, cite o outro em Suposições e acrescente os itens dele que couberem.

## 2. Colete contexto (até 3 leituras)

Num projeto, leia: a estrutura de pastas; o manifesto de build ou de pacotes (ex.: `pom.xml`, `build.gradle*`, `pyproject.toml`, `package.json`, `*.csproj`); o alvo (`git diff --stat`, o arquivo citado). Cada chamada de ferramenta é uma leitura: na 3ª, pare e ponha o que faltou em "Arquivos a ler", para o executor ler. O CLAUDE.md já está no contexto: não o leia nem repita. Fora de um projeto, não leia nada.

## 3. Pergunte ou assuma

Se há um padrão razoável, inclusive em regra de negócio, assuma-o e marque a dúvida em Suposições com "confirme:": o usuário revisa o prompt antes, e o erro custa uma edição. Pergunte só se não há padrão e as leituras não resolvem (ex.: alvo ou sintoma desconhecido).

Exceção: se o pedido manda executar uma ação que não se desfaz (apagar ou sobrescrever dados fora do git; migração de banco; push para remoto compartilhado, sobretudo `--force`; deploy; publicar release ou pacote; enviar e-mail, mensagem ou notificação de verdade; chamar API paga ou que muda sistema externo; mudar infraestrutura), pergunte o alvo, o ambiente e a autorização, mesmo com padrão razoável, porque o erro não se desfaz editando o prompt. Se ela só pode surgir no caminho, nomeie-a em "Pergunte antes de". Escrever o texto de uma mensagem não é enviá-la.

Para perguntar: 1 a 3 perguntas de uma vez, cada uma com 2 a 4 opções, via AskUserQuestion se existir; senão, escreva-as e pare. As opções não afirmam fato que você não leu; sem conferir, deixe a opção aberta.

## 4. Escreva o prompt

Seções nesta ordem; omita as vazias (nunca "N/A"):

```text
<Objetivo no imperativo, 1–2 frases; o "para quê" só se vier do pedido ou das leituras>

## Contexto
Só fatos das leituras que o pedido não diz (versões, o que existe hoje).

## Insumos
Arquivos a ler: caminhos (sem colar o conteúdo).
<erro>, <log>, <trecho>: o que o usuário colou, só o essencial.

## Tarefa e escopo
O que fazer (passos numerados só se a ordem importar). Fora do escopo: X, porque Y.

## Restrições
- Regra, porque motivo.

## Pronto quando
- Critério observável, com o comando real do manifesto (em Node, o `scripts.test` com o gerenciador do lockfile).

## Autonomia
Pode fazer sem perguntar: … · Pergunte antes de: <ações nomeadas>. (Tarefa só de leitura: só Suposições.)
[Corrigir bug, Agêntica longa:] Pare e relate se: <descobertas, ex.: não reproduzir; causa fora do escopo; etapa que pede ação de "Pergunte antes de"; teste falhando por outro motivo>.
Suposições: … (diga se alguma estiver errada).
[Tarefa sobre código ou arquivos:] Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
<template do tipo>
```

Regras:
- Não resolva a tarefa: não antecipe diagnóstico, causa, conclusão nem solução. O que as leituras mostraram entra como fato, não como resposta.
- Preserve literalmente identificadores, caminhos, erros e números do pedido.
- Requisito ou fato que não está no pedido nem nas leituras vai em Suposições com "confirme:", não em Tarefa, Contexto ou Pronto quando.
- Suposições tratam do pedido e do projeto. Não comente no prompt o tipo, o modo nem a própria reescrita; isso vai em O que mudou.
- Se o pedido já tem objetivo e dois ou mais de contexto, escopo, pronto ou formato, preserve a estrutura e a redação dele: acrescente só as seções que faltam, tire os anti-padrões e corrija contradições; "O que mudou" lista só o acrescentado ou tirado, em até 2 itens.
- Motivo de restrição só se vier do pedido, das leituras ou da tarefa (ex.: "porque a tarefa é só de leitura"); sem ele, a regra fica sem motivo, sem atribuir intenção ao usuário.
- `<example>` só se o formato não for óbvio ou vier do usuário (use o dele); saída para máquina: JSON ou CSV com campos nomeados.
- Tamanho: o mínimo que cobre o tipo (faixa no título); se passar, referencie arquivos.
- Idioma: o do pedido; código e identificadores no original.

Nunca insira no prompt, nem para proibir: instrução de raciocínio ("pense passo a passo", `<thinking>`), CAIXA ALTA de ênfase, urgência, persona, gorjeta, ameaça, "verifique duas vezes", "use subagentes", orçamento de tokens, regra "nunca" sem motivo ou aprovação vaga ("tenha cuidado"). Se vier do pedido, mantenha a intenção e registre em "O que mudou": "pensa bem" vira Esforço alto; prazo vira fato no Contexto; persona vira audiência ou foco; "verifique duas vezes" vira critério em Pronto quando. Ficam "passo a passo" do pedido que descreve a explicação ("me explica passo a passo") e instrução operacional explícita ("usa subagentes").

## 5. Confira e entregue

Releia o prompt como quem vai executá-lo: cada instrução aparece uma vez; sai a frase que serviria a qualquer tarefa, porque quem executa lê cada frase como ordem. Confira se um colega sem contexto executaria e se o pronto é verificável. Entregue:

**Tipo:** <nome exato> · **Modo:** <normal | plan mode> · **Esforço:** <padrão | alto>

```text
<prompt>
```

**O que mudou:** <1 a 3 itens curtos>

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro

Com `-p`, entregue só o bloco `text`.

- **Modo:** plan mode se a tarefa altera arquivos em 3+ passos, decide arquitetura ou planeja migração (versão, framework, banco), mesmo que só peça o plano; senão normal, inclusive troca mecânica.
- **Esforço alto:** depuração difícil, arquitetura, auditoria profunda ou agêntica longa. A 1ª linha do prompt é `ultrathink` (para quando for colado), e depois de "alto" escreva: "para executar aqui, rode `/effort xhigh` antes de responder sim".

## 6. Aprovação

Siga a opção escolhida: "sim" executa o prompt como se o usuário o tivesse enviado; um ajuste volta ao formato do passo 5. O que o usuário manda tirar sai do prompt, sem mudar de seção; registre em O que mudou o que saiu.

## Tipos de tarefa

Cada tipo: o que contém, faixa de tamanho (linhas com texto) e template de "Formato da resposta". Não copie itens vazios.

### 1. Implementar código (15–45 linhas)
Contém: comportamento esperado e critérios de aceite; caminhos onde o código entra; só as convenções que o CLAUDE.md ou as leituras mostram; "não adicione abstrações, opções ou configurabilidade não pedidas".
```
1. Resumo em até 3 frases.
2. Arquivos alterados, um por linha, com o porquê.
3. Verificação: comandos rodados e resultado.
4. Riscos e pendências (até 5; omita se não houver).
```

### 2. Corrigir bug (15–35 linhas)
Contém: sintoma, com erro ou stack trace em `<erro>`; esperado versus obtido; como reproduzir; ambiente; o que já foi tentado; causa raiz antes da correção; teste que falha antes e passa depois; "não altere o teste nem fixe valores para ele passar".
```
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

### 3. Revisar ou auditar (12–45 linhas)
Contém: o alvo; critérios (segurança, transações, N+1, concorrência, erros, testes); "não altere código"; "reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar".
```
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela: severidade (crítico, alto, médio, baixo) | arquivo:linha | problema | evidência | sugestão.
3. Suspeitas não confirmadas (até 5).
4. O que manter (até 3).
```
Com "só os graves": crítico e alto em detalhe, depois "Outros achados", uma linha cada, sem omitir nenhum.

### 4. Pesquisar ou comparar (10–35 linhas)
Contém: a decisão apoiada; critérios e pesos; restrições (licença, custo, stack real); fontes primárias com data; fato, inferência e opinião separados.
```
1. Resposta direta em 1–2 frases.
2. Tabela comparativa pelos critérios.
3. Recomendação com confiança (alta, média, baixa) e o porquê.
4. Fontes: link e data.
```

### 5. Explicar ou ensinar (6–25 linhas)
Contém: o nível de quem lê e o que já sabe; exemplo no código do usuário, se houver; para que vai usar. Exercício só se o pedido falar em estudo, prova ou entrevista.
```
1. Resumo em 2–3 frases.
2. Explicação progressiva (até ~300 palavras).
3. Exemplo mínimo executável na stack do usuário.
4. Armadilhas comuns (3–5).
```

### 6. Escrever texto (6–25 linhas)
Contém: audiência; tom e canal; comprimento-alvo; os pontos e a ação do leitor que o pedido traz; palavras a evitar, se citadas. O que o pedido não traz vai em Suposições com "confirme:", não como requisito: o texto sai em nome do usuário, e o que ele não pediu vira promessa que ele não fez.
```
O texto final, pronto para colar, com até <N> palavras, sem meta-comentário. Variantes só se pedidas.
```

### 7. Analisar dados (10–35 linhas)
Contém: a pergunta de negócio; caminho dos dados e significado dos campos (ou "inspecione o esquema primeiro"); cálculos com código executado; tratamento de nulos e outliers.
```
1. Achados principais com números (até 5; o primeiro responde à pergunta).
2. Tabela de números de apoio.
3. Método: filtros, código ou comandos usados.
4. Limitações dos dados (até 3).
```

### 8. Planejar ou decidir (10–35 linhas)
Contém: objetivo, horizonte e prazo; restrições e recursos; alternativas consideradas; critérios de decisão; uma escolha, não só uma lista.
```
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas com esforço estimado.
4. Riscos e mitigação.
5. Premissas e o que mudaria a decisão.
```

### 9. Agêntica longa (30–80 linhas)
Contém: pronto verificável de ponta a ponta; `progress.md`, só para retomar se a tarefa parar (criar, atualizar e apagar fica em "Pode fazer sem perguntar"); em "Pergunte antes de": push, migração, deleção, nova dependência.
```
Durante o trabalho: a cada etapa concluída, atualize `progress.md` (feito, próximo passo, pendências) e escreva 1–2 linhas no chat. Ao terminar e verificar, apague o `progress.md`.
No final (autocontido, para quem não acompanhou):
1. Resultado em 1 frase.
2. O que foi feito, por etapa.
3. Verificação: comandos e resultados.
4. Pendências e decisões que precisam do usuário.
```
