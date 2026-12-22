# 58-skill

- pedido: `coloco flyway agora ou deixo o ddl-auto=update mais um tempo? lembrando q tem email duplicado em cliente. me ajuda a decidir`
- exit: 0 · custo_usd: 0.3188

## Entrada

```
ultrathink

Me ajude a decidir se adoto o Flyway agora ou se mantenho `ddl-auto=update` por mais um tempo, levando em conta que há e-mails duplicados na tabela de `Cliente`.

## Contexto
- Spring Boot 3.3.5, Java 21, PostgreSQL 16. O `pom.xml` não tem `flyway-core` nem `flyway-database-postgresql`.
- Entidades: `Cliente`, `Pedido`, `ItemPedido`. Em `Cliente.java`, `email` não tem `unique`. O comentário no código diz "sem unique: há duplicados em produção".
- Há um `AuthController` e um `ClienteRepository`.

## Insumos
Arquivos a ler: `src/main/resources/application.properties`, `src/main/java/com/exemplo/loja/model/*.java`, `src/main/java/com/exemplo/loja/controller/AuthController.java`, `src/main/java/com/exemplo/loja/repository/ClienteRepository.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.

## Tarefa e escopo
1. Veja como o `email` de `Cliente` é usado hoje (login, buscas no repositório) e o que os duplicados afetam.
2. Compare pelo menos três opções: (a) Flyway agora, com uma baseline do schema atual; (b) Flyway agora, com uma baseline mais uma migration que trata os duplicados e cria o unique; (c) manter `ddl-auto=update` por enquanto e definir quando migrar.
3. Escolha uma opção. Para os duplicados, proponha uma estratégia (ex.: mesclar, marcar como inativo, renomear) e não a aplique.
Fora do escopo: alterar arquivos, criar migrations e acessar o banco, porque a tarefa é só decidir.

## Restrições
- Não rode nenhum comando contra um banco nem altere o `pom.xml` ou o `application.properties`, porque a tarefa é só de leitura.
- Diferencie o que está confirmado no código do que é inferência sobre os dados de produção.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: o banco de produção já existe, foi criado pelo `ddl-auto=update` e tem dados reais.
- confirme: o e-mail deveria ser único por regra de negócio.
- confirme: não há prazo nem release marcada que pese na escolha.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Recomendação e motivo principal (até 3 frases).
2. Opções com prós e contras (até 4).
3. Etapas da opção escolhida, com esforço estimado, incluindo o tratamento dos duplicados.
4. Riscos e mitigação (ex.: divergência entre a baseline e produção, perda de dados ao deduplicar).
5. Premissas e o que mudaria a decisão.
```

## Resultado

### Resposta final

Já li todos os arquivos (e também `PedidoController`, `PedidoService` e `PedidoRepository`, para ver onde mais o e-mail e o `Cliente` aparecem). Não alterei nada nem acessei o banco. Segue a análise.

---

## 1. Recomendação

**Adote o Flyway agora só com a baseline (opção a) e trate os duplicados em seguida, em migrations V2/V3 próprias, numa release separada.** O schema hoje é pequeno (3 tabelas), então fazer a baseline agora é barato e fica mais caro a cada mudança feita pelo `update`. Já a deduplicação depende de dados de produção que ninguém analisou e de decisões de negócio (que registro fica, que senha vale), e juntar as duas coisas no primeiro deploy do Flyway arrisca o passo mais sensível.

## 2. Opções

**Como o `email` é usado hoje (confirmado no código):**
- O único uso é o login: `AuthController.java:9` chama `findFirstByEmail(email)` (`ClienteRepository.java:3`). Esse método vira `... where email = ? limit 1` **sem `ORDER BY`**, então no PostgreSQL a linha escolhida entre duplicados não é garantida.
- A senha é comparada com a linha que veio (`AuthController.java:10`). Se os duplicados tiverem senhas diferentes, o mesmo usuário pode ter o login negado de vez em quando ou entrar no registro errado.
- O token só carrega o e-mail (`AuthController.java:11`), não o `id`. Qualquer código que use o token herda essa ambiguidade.
- `Pedido.cliente` é FK para `cliente` (`Pedido.java:6`), e `findByClienteId` (`PedidoRepository.java:3`) busca por id. Se um usuário tem pedidos espalhados entre os duplicados, ele só vê os de uma das linhas. Mesclar duplicados exige trocar o `pedido.cliente_id`.
- **Nada no repositório cria ou altera `Cliente`** (não há cadastro nem `save`). *Inferência:* os duplicados vieram de outro sistema, de uma importação ou de código antigo, e esse lugar pode continuar inserindo.
- `@GeneratedValue` sem estratégia no Hibernate 6 usa as sequences `cliente_seq`, `pedido_seq` e `item_pedido_seq` com incremento de 50. A baseline precisa reproduzir isso.
- O único teste (`PedidoServiceTest`) é unitário com mocks e não usa banco. **Nenhum teste valida o schema** hoje.

| Opção | Prós | Contras |
|---|---|---|
| **(a) Flyway + só a baseline** ✅ | Risco baixo: a baseline só grava uma linha em `flyway_schema_history`. Acaba a divergência de schema já. Abre caminho para migrations de dados revisáveis. | Os duplicados e o login não determinístico continuam até a V2/V3. Exige tirar um dump do schema de produção. |
| **(b) Flyway + baseline + dedup + unique, tudo junto** | Resolve tudo numa entrega. | O primeiro deploy do Flyway carrega uma migration de dados irreversível na prática. Exige a regra de mesclagem fechada antes de começar. Se falhar, fica difícil saber se o problema foi a baseline ou a dedup. |
| **(c) Manter o `ddl-auto=update` e migrar depois** | Esforço zero agora. | O `update` não faz migração de dados, então a dedup viraria SQL manual sem histórico. Ele também nunca remove colunas, então a divergência só cresce. Se alguém puser `unique` na entidade, ele tenta criar a constraint, falha por causa dos duplicados e só registra no log. Na prática, (c) vira "nunca". |
| **(d) Variante de (a): baseline agora + V2/V3 na release seguinte** | É a forma concreta de executar (a): separa o risco de schema do risco de dados. | Duas janelas de deploy em vez de uma. |

## 3. Etapas da opção escolhida

| # | Etapa | Esforço |
|---|---|---|
| 1 | **Pegar o schema real:** alguém com acesso roda `pg_dump --schema-only` em produção (e em staging). Comparar com o que as entidades esperam: colunas que sobraram, nomes de índices e FKs, sequences com `INCREMENT 50`. | 0,5 d |
| 2 | **Adicionar o Flyway:** `flyway-core` + `flyway-database-postgresql` (o Boot 3.3.x gerencia o Flyway 10, que separou o módulo do PostgreSQL). Criar `V1__baseline.sql` **a partir do dump de produção**, não do DDL gerado pelo Hibernate. Configurar `spring.flyway.baseline-on-migrate=true`, `baseline-version=1` e trocar `ddl-auto` para `validate`. | 0,5–1 d |
| 3 | **Testar:** um teste com Testcontainers (PostgreSQL 16) sobe um banco vazio, aplica a V1, e o `validate` precisa passar. Depois, numa cópia restaurada de produção, confirmar que a baseline é registrada sem executar a V1. | 1 d |
| 4 | **Deploy** em staging e depois em produção. Conferir `flyway_schema_history`. Para voltar atrás, basta o artefato anterior: a baseline não altera tabelas. | 0,5 d |
| 5 | **Medir os duplicados** (consultas só de leitura, feitas por quem tem acesso): grupos por `lower(trim(email))`, quantos pedidos cada linha tem, se as senhas diferem dentro do grupo. Com isso, o negócio aprova a regra de mesclagem. | 0,5–1 d + decisão |
| 6 | **Paliativo no código, já na release da V2:** deixar o login determinístico e filtrar por `ativo`. | junto da etapa 7 |
| 7 | **V2: mesclar e marcar como inativo (não apagar).** Ver a estratégia abaixo. | 1–2 d |
| 8 | **V3: unique parcial,** `CREATE UNIQUE INDEX CONCURRENTLY ... ON cliente (lower(email)) WHERE ativo`, num script fora de transação (no Flyway 10 isso se configura com `executeInTransaction=false` num `.conf` do script). Ajustar a entidade para normalizar o e-mail ao gravar. | 0,5 d |

**Total estimado: 5–7 pessoa-dias**, mais o tempo da decisão de negócio na etapa 5.

**Estratégia para os duplicados: mesclar num sobrevivente e inativar os demais.**
- Agrupar por `lower(trim(email))`. *Inferência:* parte dos "duplicados" pode ser só diferença de maiúsculas ou espaços.
- O sobrevivente é a linha com o pedido mais recente (maior `pedido.id`, a aproximação disponível) e, se empatar, o menor `cliente.id`. **Confirmado:** não existe `created_at` nem último login, então não há critério melhor no schema atual.
- Antes de qualquer mudança, copiar as linhas afetadas e o par (`pedido_id`, `cliente_id` antigo) para tabelas de backup (`cliente_dedup_backup`, `pedido_cliente_backup`). Isso deixa a operação reversível.
- Apontar `pedido.cliente_id` dos duplicados para o sobrevivente.
- Adicionar as colunas `ativo boolean default true` e `mesclado_em_id bigint` aos duplicados, marcando `ativo=false`. **Não renomear e-mails:** o índice parcial `WHERE ativo` dispensa isso e preserva o dado original.
- Se as senhas diferirem, manter a do sobrevivente e avisar os afetados. **Confirmado:** não existe fluxo de redefinição de senha no código, então isso precisa ser combinado com o negócio.

## 4. Riscos e mitigação

| Risco | Mitigação |
|---|---|
| A baseline diverge de produção (colunas que o `update` nunca removeu, sequences, nomes de constraints) | Gerar a V1 a partir do dump de produção. Comparar o schema de um banco criado pela V1 com o de produção. `ddl-auto=validate` derruba a subida se a entidade não bater. |
| Ambientes diferentes entre si (bancos de dev criados pelo `update` em momentos diferentes) | Recriar os bancos de dev a partir da V1. Usar `baseline-on-migrate` só onde já existe dado. |
| Perda de dados na dedup | Nada é apagado (soft merge), há tabelas de backup e tudo roda em transação. Ensaiar antes numa cópia de produção. Conferir que a contagem de pedidos por e-mail normalizado é igual antes e depois. |
| Sobrevivente errado ou usuário bloqueado por senha | Regra aprovada pelo negócio na etapa 5. Lista de afetados e comunicação a eles. Reversão possível pelos backups. |
| Novos duplicados entre a análise e a V3 | A V3 falha sem causar dano se aparecerem. Antes disso, descobrir **quem insere em `cliente`**, já que não é este código. |
| Lock na criação do índice | Usar `CONCURRENTLY`, fora de transação. |
| Outro sistema começa a falhar ao inserir e-mail repetido depois da V3 | Mapear e avisar esse sistema antes da V3. |

**Fora do escopo, mas notei:**
- A senha é comparada em texto puro (`AuthController.java:10`).
- O token é só Base64 de `email:timestamp`, sem assinatura, então dá para forjar.
- A mensagem de erro revela se o usuário existe (`AuthController.java:9`).
- O `spring-boot-starter-security` está no `pom.xml`, mas não encontrei configuração de segurança.

Vale tratar isso à parte.

## 5. Premissas e o que mudaria a decisão

**Suas suposições:** o código é compatível com as três, mas só dá para confirmar parte delas por ele.
- *Produção existe, foi criada pelo `update` e tem dados:* é coerente com o comentário em `Cliente.java:7` e com `ddl-auto=update`. Não dá para confirmar pelo código. O `application.properties` aponta para `localhost` sem credenciais, então a configuração de produção está em outro lugar (*inferência*).
- *O e-mail deveria ser único:* coerente com ele ser a chave do login. Falta saber se a unicidade deve ignorar maiúsculas e minúsculas. Assumi que sim.
- *Sem prazo:* assumi como você disse.

**O que mudaria a decisão:**
- **Poucos duplicados, sem pedidos e com senhas iguais:** dá para ir direto de (b), numa só release.
- **Outro sistema escreve em `cliente`:** a V3 espera até esse sistema ser ajustado. A baseline (a) continua valendo.
- **O schema de produção diverge muito das entidades:** a etapa 1 cresce e pode pedir uma migration de limpeza logo depois da V1.
- **Release próxima e crítica:** (c), mas com um gatilho definido, por exemplo "migrar antes da próxima mudança de entidade ou até uma data X".

### Arquivos alterados (diff)

```diff
(nenhum)
```
