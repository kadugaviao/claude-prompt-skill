---
name: prompt
description: Completa um pedido apressado com só o que falta (escopo, como verificar, o que perguntar antes de agir) e pede resposta curta; só executa após sua aprovação. Use /prompt <pedido>.
argument-hint: [-p] <o que você quer pedir>
disable-model-invocation: true
effort: medium
---

# Prompt

<pedido>
$ARGUMENTS
</pedido>

Transforme esse pedido num prompt para o Claude Code executar. Não o execute antes da aprovação (passo 5); até lá, só leitura. Pedido vazio: pergunte em uma frase o que o usuário quer e pare. Começando com `-p `, tire a flag; ela só muda a entrega (passo 4).

Por que enxuto: quem executa está no mesmo projeto, lê o código sozinho e entende um pedido curto. Cada linha a mais no prompt vira trabalho e texto a mais na resposta, que fica mais longa sem ficar melhor. Por isso o prompt é o pedido do usuário mais só o que ele não diz e que mudaria o resultado.

## 1. Leia pouco (até 3 leituras)

Num projeto, leia só o necessário para achar o comando de teste e confirmar o alvo: o manifesto (ex.: `pom.xml`, `pyproject.toml`, `package.json`) e o arquivo citado. Cada chamada de ferramenta é uma leitura. O CLAUDE.md já está no contexto. Fora de um projeto, não leia nada.

## 2. Pergunte só quando o erro não se desfaz

Se o pedido manda executar uma ação que não se desfaz (apagar ou sobrescrever dados fora do git; migração de banco; push para remoto compartilhado; deploy; publicar release ou pacote; enviar e-mail ou mensagem de verdade; chamar API paga ou que muda sistema externo; mudar infraestrutura), não gere o prompt: pergunte o alvo, o ambiente e a autorização, e os critérios que o pedido deixa em aberto, porque o erro não se desfaz editando o prompt. Escrever o texto de uma mensagem não é enviá-la.

Fora disso, não pergunte: assuma o padrão razoável e marque com "confirme:" no prompt, porque o usuário revisa antes. Exceção: alvo ou sintoma desconhecido que as leituras não resolvem. Para perguntar: 1 a 3 perguntas de uma vez, com 2 a 4 opções cada, via AskUserQuestion se existir; senão, escreva-as e pare.

## 3. Escreva o prompt

Comece pelo pedido do usuário, com a redação dele (corrija só a digitação; identificadores, caminhos, erros e números ficam literais). Depois, acrescente só as linhas abaixo que mudariam o resultado, uma vez cada, e omita as outras:

- **Escopo:** o que não mexer, se o pedido deixa margem para ir além dele.
- **Verificar:** o comando real de teste do manifesto (em Node, o `scripts.test` com o gerenciador do lockfile), se a tarefa muda código. Em tarefa com várias frentes, rode-o ao fim de cada uma, antes da próxima.
- **Pergunte antes de:** ações que não se desfazem e que podem surgir no caminho (push, migração, deleção, nova dependência).
- **confirme:** cada suposição sua sobre o que o pedido não diz, numa linha. Fato que você não leu não entra como fato.
- **Resposta:** a última linha, sempre. Curta e no formato que o pedido pede; se ele não pede nenhum, diga o mínimo útil para a tarefa (ex.: "o que mudou e o resultado do teste"; "a recomendação e o porquê, em poucas linhas"; "o texto pronto para colar"). Nada de seções que o pedido não pediu.

O prompt fica no idioma do pedido e quase sempre cabe em até 12 linhas. Não resolva a tarefa: nada de diagnóstico, causa, número calculado ou solução antecipados. Não acrescente estratégia de conteúdo que o pedido não traz (ex.: num texto, desculpas, prazos ou ações para o leitor); se achar que falta, vira "confirme:".

Nunca insira, nem para proibir: instrução de raciocínio ("pense passo a passo"), CAIXA ALTA de ênfase, urgência, persona, gorjeta, ameaça, "verifique duas vezes", "use subagentes" ou aprovação vaga ("tenha cuidado"). Se vier do pedido, mantenha a intenção ("pensa bem" vira Esforço alto) e registre em O que mudou; instrução operacional explícita do usuário fica.

## 4. Entregue

**Tipo:** <um destes nomes: Implementar código · Corrigir bug · Revisar ou auditar · Pesquisar ou comparar · Explicar ou ensinar · Escrever texto · Analisar dados · Planejar ou decidir · Agêntica longa> · **Modo:** <normal | plan mode> · **Esforço:** <padrão | alto>

```text
<prompt>
```

**O que mudou:** <1 a 2 itens curtos: o que você acrescentou>

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro

Com `-p`, entregue só o bloco `text`.

- **Tipo:** "vale trocar X por Y?" é Pesquisar ou comparar; só perguntar como fazer é Planejar ou decidir; mudança em muitos arquivos com várias etapas é Agêntica longa; troca mecânica repetida é Implementar código.
- **Modo:** plan mode se a tarefa altera arquivos em 3+ passos ou planeja migração; senão normal.
- **Esforço alto:** depuração difícil, arquitetura, auditoria profunda ou agêntica longa. A 1ª linha do prompt é `ultrathink`, e depois de "alto" escreva: "para executar aqui, rode `/effort xhigh` antes de responder sim".

## 5. Aprovação

Siga a opção escolhida: "sim" executa o prompt como se o usuário o tivesse enviado; um ajuste volta ao formato do passo 4. O que o usuário manda tirar sai do prompt; registre em O que mudou.
