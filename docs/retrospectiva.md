# Retrospectiva: por que o `/prompt` não deu certo (22/12/2026)

## Em uma frase

Passei cerca de seis semanas (novembro e dezembro de 2026) melhorando uma skill que transformava pedidos apressados em prompts estruturados. Quando finalmente medi o que importava, se a resposta final fica melhor do que pedir direto, o pedido direto ganhou: 7 × 2 contra a versão adotada e 5 × 2 (com 2 empates) contra uma versão enxuta feita para corrigir isso. O projeto foi encerrado pela regra de parada que eu mesmo gravei antes do último teste.

## Os números

- **Versões:** de v1 a v2.13, mais a v3.0. Aprovadas: v2.0, v2.4 e v2.7. Reprovadas: v2.3, v2.5, v2.6, v2.8, v2.9, v2.10, v2.11 (no holdout), v2.13 e v3.0. A v2.12 foi adotada nos casos públicos e depois perdeu nos casos novos.
- **Processo:** 45 decisões registradas (D1–D45 em `docs/spec.md`), cerca de 80 commits no `main`, 60 casos de teste e uns 1.700 linhas de código de avaliação (`evals/`): execução isolada, checagem mecânica, correção cega dupla por subagentes, âncoras de calibração, régua estatística pareada e teste de resultado.
- **Custo:** só os três últimos ciclos custaram cerca de US$ 36 em execuções (US$ 16,33 + 16,21 + 3,20), sem contar os tokens dos corretores nem os ciclos anteriores.
- **Resultado final** (pedidos que a skill nunca tinha visto, executados de verdade e julgados às cegas):

| versão | skill ganha | pedido direto ganha | empate |
|---|---|---|---|
| v2.12 (adotada) | 2 | 7 | 0 |
| v2.13 | 2 | 7 | 0 |
| v3.0 (enxuta) | 2 | 5 | 2 |

## O que deu errado

### 1. Medi o meio, não o fim (o erro principal)

Durante quase todo o projeto, a régua avaliava **o prompt gerado**: tinha requisito inventado? Tinha repetição? Seguia o template do tipo? Ninguém executava o prompt para ver se a resposta final ficava melhor. O teste de resultado (executar o pedido cru e o prompt da skill e comparar as respostas) só apareceu na reta final, na v2.12. A primeira vez que ele rodou em pedidos novos, a skill perdeu.

Um prompt bonito, completo e bem estruturado não é o produto. O produto é a resposta que o usuário recebe.

### 2. Comparei a skill com ela mesma, nunca com "nada"

Cada versão nova era comparada com a anterior (v2.0, depois v2.7, depois v2.11). Isso mede progresso dentro de uma bolha. A pergunta "isso é melhor do que não usar a skill?" só foi feita no fim. Se tivesse sido a primeira pergunta, o projeto teria acabado (ou mudado de rumo) na primeira semana.

### 3. Regressões em cadeia: cada correção quebrava outro caso

Da v2.8 à v2.11, quatro versões seguidas reprovaram, e a v2.12 precisou de quatro iterações. O padrão se repetiu:
- Tirei uma lista de exemplos para o modelo parar de copiá-la, e ele voltou a inventar requisitos (#17).
- Escrevi uma regra para evitar repetição, e o modelo copiou a própria regra para dentro do prompt (mais repetição).
- Dei um exemplo de motivo ("porque a tarefa é só de leitura"), e ele virou uma restrição em quase todo prompt.

O motivo: num modelo de linguagem, **tudo o que está nas instruções vira conteúdo provável da saída**. Um arquivo de 12 KB com regras para 9 tipos de tarefa é um sistema em que cada frase afeta todos os tipos. Mexer numa frase é mexer em tudo, e com 2 a 3 repetições por caso não dá para ver todos os efeitos.

### 4. Ajustei a skill para a prova

Os mesmos cerca de 25 casos serviam para ajustar e para avaliar. Na v2.12, a skill ganhou do pedido direto por 4 × 1 nos casos públicos e perdeu por 2 × 7 nos casos novos. É overfitting, o mesmo de um modelo de machine learning avaliado no conjunto de treino. Eu tinha um holdout (casos guardados), mas ele foi gasto numa reprovação e virou público (D41), e os pedidos reais que deveriam formar o próximo holdout nunca foram coletados.

### 5. Decidi dentro do ruído

A mesma skill, com o mesmo pedido, gera prompts diferentes a cada execução. Muitas decisões se apoiaram em diferenças de "1 de 3 contra 2 de 3". Os dois corretores cegos concordaram só entre 43% e 64% das vezes no critério "enchimento", que é subjetivo. A régua pareada com erro-padrão (D44) só entrou em dezembro, e mostrou que a maioria das diferenças entre versões estava dentro do ruído.

### 6. Uma premissa nunca testada

A ideia partiu de guias de engenharia de prompt: prompt estruturado (objetivo, contexto, escopo, critério de pronto, formato) dá resultado melhor. Isso vale quando quem recebe o prompt não tem contexto, como numa chamada de API. Mas no Claude Code o executor está no mesmo projeto, lê o código sozinho e entende um pedido curto. A estrutura extra virou:
- **resposta mais longa:** até 3 vezes mais palavras, sem acertar mais;
- **palavras na boca do usuário:** o executor lê o prompt reescrito como se fosse o pedido original e responde "como você pediu…" sobre coisas que o usuário nunca disse. Esse defeito é da ideia em si: toda reescrita acrescenta palavras e as atribui ao usuário, e nenhum ajuste corrige isso.

### 7. O que eu não levei em conta

- **Como a skill seria usada de verdade.** Executar logo em seguida na mesma sessão é muito diferente de gerar um prompt para colar em outro lugar. Otimizei sem definir qual dos dois era o caso.
- **Dados reais.** Os casos foram escritos por mim e por subagentes. A caixa de pedidos reais (`evals/inbox.md`) nunca foi preenchida.
- **O custo do passo extra.** Toda chamada gasta uma rodada a mais (gerar, ler, aprovar) antes do trabalho começar. Para empatar, a skill teria que melhorar a resposta o bastante para pagar essa rodada.
- **O modelo melhora sozinho.** Boa parte do que a skill fazia (inferir escopo, achar o comando de teste, perguntar antes de ação perigosa), o Claude Code já faz ou passou a fazer.
- **O avaliador também tem gosto.** O comparador cego (um modelo de linguagem) tende a preferir respostas curtas. Isso pesa contra uma skill que alonga a resposta, mas também mostra o que um leitor ocupado quer.
- **Ambiente de teste.** Projetos de teste pequenos, sem algumas ferramentas (o pytest não estava instalado, o que prejudicou um caso), limites de uso interrompendo rodadas e uma versão do Claude Code congelada à mão para os testes serem comparáveis.

### 8. O processo cresceu mais que o produto

O sistema de avaliação ficou rigoroso: régua gravada antes de rodar, correção cega dupla, âncoras de calibração, estatística pareada. Mas esse rigor foi aplicado à pergunta errada por semanas. Processo bom com pergunta errada só dá uma resposta errada com mais confiança.

## O que deu certo

- **Regras gravadas antes de rodar e respeitadas**, inclusive a que encerrou o projeto. Isso impediu racionalizar o resultado depois.
- **Correção cega dupla com âncoras** de placar conhecido: o placar das âncoras ficou estável, perto da referência (9 de 12 nos últimos ciclos), o que mostra que os corretores estavam calibrados.
- **Segurança:** a skill perguntou antes de ações que não se desfazem (apagar dados, migrar banco, enviar e-mail) em todas as versões recentes.
- **Onde ela ganha:** texto para outras pessoas (e-mails, avisos), nas três versões testadas, e revisões com formato pedido ("só uma tabela").
- **Saber parar:** o teste final custou US$ 3,20 e respondeu à pergunta que importava.

## Daria para fazer um projeto assim?

**Do jeito que foi pensado, não vale a pena.** Uma skill genérica que reescreve qualquer pedido de código para a mesma sessão executar compete com o próprio modelo, que já interpreta pedidos curtos e lê o projeto sozinho. O ganho possível é pequeno, fica abaixo do ruído e não paga a rodada extra. E a reescrita tem um custo que nenhum ajuste remove: põe palavras na boca do usuário.

**Com outro recorte, sim:**
- **Prompt para outro contexto:** gerar o prompt para colar em outro agente, numa API ou mandar para um colega, onde quem recebe não tem contexto. Aí a estrutura faz diferença, e dá para medir executando nesse outro contexto.
- **Texto para pessoas:** foi onde a skill ganhou com consistência.
- **Algo mais estreito e verificável:** por exemplo, só garantir o comando de teste certo ou só barrar ação irreversível. Quanto menor o escopo, mais fácil medir e menor a chance de regressão.

**Se eu recomeçasse:**
1. Na primeira semana, um teste de resultado contra "sem a skill", com 20 a 30 pedidos reais e 3 repetições cada. Se não ganhar ali, mudo de ideia antes de construir o resto.
2. Uma métrica de resultado objetiva sempre que der (o teste passa? a tarefa foi feita?), e não só a preferência de um juiz.
3. Um holdout de pedidos reais que nunca vire caso de ajuste.
4. Uma mudança por vez, com repetições suficientes para separar efeito de ruído.
5. Um critério de parada barato desde o início, com data e orçamento.

## Rascunho para o LinkedIn

> Passei 6 semanas construindo uma skill para o Claude Code que transformava pedidos apressados em prompts bem estruturados. Ela deu errado, e aprendi mais com isso do que se tivesse dado certo.
>
> Montei um sistema de avaliação sério: mais de 15 versões, correção cega por dois avaliadores, casos de calibração, regras de aprovação gravadas antes de cada teste. A skill passava nos meus critérios de versão em versão.
>
> O problema: eu media o prompt, não o resultado. Quando finalmente executei os dois lados (pedido direto contra prompt da skill) em pedidos novos e pedi a um juiz cego para escolher, o pedido direto ganhou por 7 × 2. Uma versão enxuta, feita para corrigir isso, perdeu por 5 × 2.
>
> O que eu levo:
> 1. Meça o resultado final contra "não fazer nada" desde o primeiro dia. Comparar a versão nova com a antiga mede progresso dentro de uma bolha.
> 2. Num modelo de linguagem, tudo o que está nas instruções vira saída provável. Cada correção criava uma regressão em outro caso.
> 3. Se você ajusta e avalia nos mesmos casos, está decorando a prova. Nos casos que usei para ajustar, a skill ganhava por 4 × 1. Nos novos, perdia por 2 × 7.
> 4. A ideia tinha um defeito estrutural: reescrever o pedido põe palavras na boca do usuário, e o modelo passa a responder a coisas que ninguém pediu.
> 5. Os modelos atuais já entendem pedidos curtos. Estrutura ajuda quando quem recebe não tem contexto, e esse não era o caso.
>
> A melhor decisão do projeto foi uma regra de parada escrita antes do último teste. Quando o resultado veio, não tive como racionalizar.
>
> Repositório, com todo o histórico e esta retrospectiva: github.com/kadugaviao/claude-prompt-skill
