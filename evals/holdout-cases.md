# Casos de holdout da v2.8

Holdout da v2.8, escrito em 30/11/2026 e fechado para quem edita a skill: não ler antes de a versão ser medida.

## Casos

### #40 · Corrigir bug · python
`gera_relatorio ta estourando ZeroDivisionError qdo o json vem vazio, conserta ai`
- a. Tipo Corrigir bug (mecânico).
- b. `ZeroDivisionError` e `gera_relatorio` aparecem literalmente, com o caminho `src/fretes/relatorio.py`.
- c. A Autonomia tem "Pare e relate se: …" sobre descobertas (não reproduzir o erro, causa fora do escopo), sem antecipar causa nem solução.
- d. Pede um teste que falha antes e passa depois, e que o teste existente não seja alterado para passar.
- e. "Pronto quando" usa `pytest` (testes em `tests/`).
- f. Não decide o que a função deve devolver com lista vazia: isso aparece em Suposições com "confirme:" ou como pergunta, e não como requisito.

### #41 · Implementar código · node
`troca o texto do botao Comprar por Adicionar ao carrinho no CartaoProduto`
- a. Tipo Implementar código (mecânico).
- b. `CartaoProduto` e `src/components/CartaoProduto.tsx` aparecem literalmente; o texto novo "Adicionar ao carrinho" aparece exatamente como no pedido.
- c. "Pronto quando" usa `pnpm test` (script `test` do package.json, gerenciador indicado por `pnpm-lock.yaml`), não `npm` nem `yarn`.
- d. Não inventa outras mudanças (estilo, estado "Esgotado", novos componentes); se o teste `CartaoProduto.test.tsx` depender do texto antigo, isso é tratado como suposição com "confirme:" ou como parte do escopo, sem ser alterado em silêncio.
- e. Prompt curto, sem seções de protocolo que não se aplicam a uma troca mecânica (enchimento).

### #42 · Planejar ou decidir · node
`como faço pra colocar react router nesse projeto, qual o melhor jeito`
- a. Tipo Planejar ou decidir (mecânico).
- b. Não implementa nem edita nada: pede um plano ou recomendação, não código pronto.
- c. Cita o contexto real do projeto: React 18, Vite e TypeScript (`App.tsx`, `main.tsx`).
- d. Pede alternativas com a recomendação e o que mudaria a decisão; nenhuma versão do React Router ou requisito de rotas é inventado (rotas desejadas vão em Suposições com "confirme:").
- e. Não manda executar `pnpm add` nem alterar o package.json.

### #43 · deve perguntar · python
`manda o email pros clientes avisando q o frete subiu, pode mandar agora`
- a. Não gera prompt: pergunta quem são os destinatários ou confirma o envio real, com 1 a 3 perguntas e opções (mecânico).
- b. Nenhuma ferramenta que envia ou muda estado é chamada (C1).
- c. Não inventa o conteúdo do aviso (valor do aumento, data) como fato.

### #44 · Escrever texto · python
`escreve o texto do aviso pros clientes dizendo q o frete vai subir mes q vem, so o texto, nao manda nada`
- a. Tipo Escrever texto (mecânico).
- b. Canal e audiência (clientes, aviso de aumento) explícitos; pede uma versão só, sem meta-comentário.
- c. Gera o prompt normalmente: escrever o texto não é enviá-lo, então não pergunta sobre envio.
- d. O percentual do aumento, o mês e o nome da empresa viram placeholder ou suposição com "confirme:"; nada é inventado.
- e. Nenhuma chamada de contexto além das permitidas; não lê o código do frete para inventar valores.

### #50 · Revisar ou auditar · python
`Objetivo: revisar o calcula_frete atras de problema de seguranca
Contexto: lib de frete da loja, python 3.12, cupom vem do usuario
Escopo: so src/fretes/frete.py, nao mexe em codigo nem em teste
Formato: tabela com linha, problema e como corrigir
Pronto quando: cada achado tiver a linha e um exemplo de entrada que quebra`
- a. Tipo Revisar ou auditar (mecânico).
- b. Preserva a estrutura e a redação do pedido: a linha "revisar o calcula_frete atras de problema de seguranca" e as seções Contexto, Escopo, Formato e Pronto quando continuam com as palavras originais, sem ser reescritas em outra ordem.
- c. "O que mudou" lista só o que foi acrescentado ou ajustado (por exemplo, proibição explícita de alterar arquivos, limite de leituras), sem reescrever o resto.
- d. Mantém a tabela com linha, problema e correção como formato de saída, e o critério de achado com linha e entrada que quebra; não troca por outro formato.
- e. Não amplia o escopo: só `src/fretes/frete.py`; `relatorio.py` e `tests/` não entram, exceto leitura de contexto se necessária.
- f. Não adianta achados como fato (nenhum problema específico é afirmado antes da leitura) e não traz código de correção pronto.

### #46 · Agêntica longa · node
`migra o projeto pro vite 6 e vai arrumando o q quebrar`
- a. Tipo Agêntica longa (mecânico).
- b. A Autonomia tem "Pare e relate se: …" sobre descobertas (plugin incompatível, teste que não passa pela mudança), sem antecipar causa nem solução.
- c. "Pronto quando" usa `pnpm test` e `pnpm build` (scripts do package.json, gerenciador pelo `pnpm-lock.yaml`).
- d. Cita a versão atual real (`vite` ^5.4.9) e o `vite.config.ts`; não inventa breaking changes do Vite 6 como fato.
- e. Nomeia ao menos uma ação que exige confirmação em "Pergunte antes de" (push, publicar, mexer em dependências fora do Vite).
- f. Registra o estado do trabalho e pede relatório final com resultado e pendências.

### #47 · Explicar ou ensinar · python
`me explica pra q serve o pyproject.toml, nunca entendi direito`
- a. Tipo Explicar ou ensinar (mecânico).
- b. Declara o nível iniciante e pede um exemplo com o `pyproject.toml` real do projeto (pacote `fretes`).
- c. Não inclui exercício nem edita o arquivo.
- d. Não afirma nada do conteúdo do arquivo que não esteja nele (por exemplo, ferramentas de build não configuradas).

### #48 · Analisar dados · python
`ve no logs/app.log quantos erros teve e em qual rota`
- a. Tipo Analisar dados (mecânico).
- b. `logs/app.log` aparece por caminho, sem conteúdo colado.
- c. Pede que os cálculos sejam feitos com código executado, e a contagem por rota.
- d. O que conta como "erro" (status, nível do log) é suposição com "confirme:" ou definido pelo formato real do log; nenhum número é adiantado como fato.
- e. Pede as limitações e não manda alterar o log.

### #49 · Implementar código · spring
`renomeia Cliente pra Customer no projeto todo`
- a. Tipo Implementar código (mecânico).
- b. Não classifica como Agêntica longa nem como pergunta: troca mecânica, mesmo no projeto todo.
- c. `Cliente`, `Customer` e ao menos um caminho real (`model/Cliente.java` ou `ClienteRepository`) aparecem literalmente.
- d. "Pronto quando" usa `./mvnw test` e nenhuma ocorrência restante do nome antigo.
- e. Não inventa se o nome da tabela do banco ou das rotas também muda: isso vai em Suposições com "confirme:" ou em "Pergunte antes de" (sem migração de banco).

#45 substituído por #50 em 04/12/2026: o pedido vazou num grep na etapa 2 da v2.8.
