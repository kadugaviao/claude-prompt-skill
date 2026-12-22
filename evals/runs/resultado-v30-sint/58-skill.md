# 58-skill

- pedido: `coloco flyway agora ou deixo o ddl-auto=update mais um tempo? lembrando q tem email duplicado em cliente. me ajuda a decidir`
- exit: 0 · custo_usd: 0.1211

## Entrada

```
Coloco Flyway agora ou deixo o ddl-auto=update mais um tempo? Lembrando que tem email duplicado em cliente. Me ajuda a decidir.

Escopo: só análise. Não adicione dependência, não crie migration, não mude application.properties e não rode SQL no banco.
Base: pom.xml (Spring Boot 3.3.5, sem Flyway), src/main/resources/application.properties e src/main/java/com/exemplo/loja/model/Cliente.java.
confirme: o banco PostgreSQL 16 já tem dados reais (produção ou homologação) que precisam ser preservados.
confirme: a ideia é que email de cliente fique único depois.
Resposta: a recomendação (agora ou depois) e o porquê, em poucas linhas, dizendo como os emails duplicados afetam a escolha e qual seria o primeiro passo.
```

## Resultado

### Resposta final

**Recomendação: coloque o Flyway agora. Mas a constraint `UNIQUE` em email vem depois, numa migration separada.**

**Sobre as duas confirmações:** não acessei o banco, então não tenho como confirmar que há dados reais. O comentário em `Cliente.java:7` ("há duplicados em produção") indica que sim, e parti disso. Também parti da premissa de que email vai ficar único: hoje nada no código garante isso.

**Por que agora:**
- O Flyway não depende dos emails estarem limpos. O que depende é a constraint `UNIQUE`. As duas decisões são independentes, então os duplicados não são motivo para adiar o Flyway.
- O `ddl-auto=update` não resolve o problema. Ele não limpa dados e não cria a constraint de forma confiável. Se você puser `@Column(unique = true)` em `Cliente.java`, o Hibernate tenta o `ALTER TABLE`, a criação falha por causa dos duplicados, e por padrão ele só registra um aviso no log e segue. O banco continua sem a garantia e ninguém percebe.
- A limpeza dos duplicados é uma mudança de dados em produção: precisa de um script revisado, versionado e reproduzível em homologação. É exatamente o que o Flyway entrega e o `update` não.
- Quanto mais tempo o `update` fica ligado, mais o banco real se afasta do que está descrito no código, e mais difícil fica montar a baseline.

**Por que os duplicados também são urgentes:** o login em `AuthController.java:9` usa `findFirstByEmail`, sem `ORDER BY`. Com dois clientes de mesmo email, qual deles é usado é arbitrário, e a senha é comparada só com esse. Na prática, um dos clientes pode não conseguir entrar ou entrar na conta errada. Então a constraint não deve esperar muito depois do Flyway.

**Ordem sugerida:**
1. **Primeiro passo:** gerar o schema atual de produção com `pg_dump --schema-only` e usar como `V1` (baseline). Com isso o Flyway passa a controlar o schema sem tocar nos dados, e o `ddl-auto` muda para `validate`.
2. Medir os duplicados com uma consulta só de leitura (`GROUP BY lower(email) HAVING count(*) > 1`) e decidir a regra de negócio: qual registro fica e o que acontece com os pedidos dos outros.
3. Criar a `V2` com o merge ou limpeza dos duplicados e, só depois, a `V3` com o índice único, de preferência em `lower(email)`. As duas devem ser testadas antes numa cópia de produção.

Como pedido, não mudei nada: só li os arquivos e não rodei SQL.

### Arquivos alterados (diff)

```diff
(nenhum)
```
