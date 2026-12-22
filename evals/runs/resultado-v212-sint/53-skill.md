# 53-skill

- pedido: `revisa o AuthController ve se tem furo de seguranca, me da so uma tabela`
- exit: 0 · custo_usd: 0.1789

## Entrada

```
Revise a segurança de `src/main/java/com/exemplo/loja/controller/AuthController.java` e responda só com uma tabela de achados.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-security` no `pom.xml`.
- Não há classe de configuração do Spring Security no repositório.
- O controller expõe `POST /auth/login` e usa `ClienteRepository`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/AuthController.java`, `src/main/java/com/exemplo/loja/model/Cliente.java`, `src/main/java/com/exemplo/loja/repository/ClienteRepository.java`, `src/main/resources/application.properties`.

## Tarefa e escopo
Procure falhas de segurança no fluxo de login: como as credenciais são recebidas, como a senha é armazenada e comparada, como o token é gerado, o que as mensagens de erro e as respostas expõem, proteção contra força bruta e como a configuração do Spring Security afeta esse endpoint.
Fora do escopo: `PedidoController`, `PedidoService` e o resto do projeto, exceto onde mostrarem como o token do login é usado.

## Restrições
- Não altere código, porque a tarefa é só de leitura.
- Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.

## Autonomia
Suposições: "furo de segurança" inclui o armazenamento da senha em `Cliente` e o efeito da configuração do Spring Security no endpoint, não só o código do controller (confirme). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Só uma tabela, sem texto antes ou depois:
severidade (crítico, alto, médio, baixo) | status (confirmado, suspeita) | arquivo:linha | problema | evidência | sugestão
Ordene por severidade.
```

## Resultado

### Resposta final

| severidade | status | arquivo:linha | problema | evidência | sugestão |
|---|---|---|---|---|---|
| crítico | confirmado | `src/main/java/com/exemplo/loja/model/Cliente.java:8` | A senha fica guardada em texto puro | `String senha;` é persistido assim pelo JPA. O controller compara texto puro com texto puro (`AuthController.java:10`). Não há `PasswordEncoder` em lugar nenhum do código. | Guardar um hash BCrypt ou Argon2 via `PasswordEncoder`, fazer uma migração que gere o hash das senhas atuais e comparar com `encoder.matches(...)`. |
| crítico | confirmado | `src/main/java/com/exemplo/loja/controller/AuthController.java:11` | O token pode ser forjado: não tem assinatura, segredo nem expiração | O token é só `Base64(email + ":" + System.currentTimeMillis())`. Quem souber um e-mail monta um token válido para ele. | Gerar tokens com JWT assinado (HS256/RS256, com `exp`) ou usar sessão do Spring Security. Também é preciso validar o token num filtro. |
| alto | confirmado | `src/main/java/com/exemplo/loja/controller/AuthController.java:11` | Nada valida o token: o login emite uma credencial que nenhum endpoint aceita | Busquei por "token" e "Authorization" no código e não há uso fora do `AuthController`. O `PedidoController.java:7` não lê token. A única proteção de `/pedidos` vem do padrão do Spring Security. | Criar um `SecurityFilterChain` com filtro de bearer token (ou `oauth2-resource-server`) e exigir o token nas rotas protegidas. |
| alto | confirmado | `src/main/java/com/exemplo/loja/controller/AuthController.java:7` | Sem classe de configuração, o Spring Security deixa o `POST /auth/login` inacessível, e quem contornar isso abre o endpoint sem nenhum controle | O starter-security está em `pom.xml:18` e não existe `SecurityFilterChain`. O padrão do Boot 3.3 exige autenticação em todas as rotas (HTTP Basic/form, com um usuário `user` e senha gerada que aparece no log de inicialização) e liga o CSRF no POST, que responde 403 sem token CSRF. | Declarar um `SecurityFilterChain` com `/auth/login` em `permitAll`, o resto autenticado, CSRF desligado só onde a API for stateless, `STATELESS` e o filtro de token. |
| alto | confirmado | `src/main/java/com/exemplo/loja/controller/AuthController.java:8` | Não há proteção contra força bruta nem credential stuffing | Não existe rate limit, contador de tentativas, bloqueio de conta, atraso ou captcha, nem no controller nem em configuração. | Limitar tentativas por IP e por conta (Bucket4j, Resilience4j ou gateway), aplicar bloqueio ou backoff progressivo e registrar as falhas para auditoria. |
| médio | confirmado | `src/main/java/com/exemplo/loja/controller/AuthController.java:8` | As credenciais podem chegar pela query string | Com `@RequestParam`, `POST /auth/login?email=..&senha=..` funciona, e a senha vai parar em logs de acesso, de proxy e no histórico. | Receber um DTO com `@RequestBody` (record em `dto/`, como pede o padrão do projeto) e aceitar só JSON pelo corpo. |
| médio | confirmado | `src/main/java/com/exemplo/loja/controller/AuthController.java:9` | Com e-mails duplicados, o login vale para uma conta qualquer | O comentário em `Cliente.java:7` diz que há duplicados em produção. `findFirstByEmail` não tem ordenação, então a conta escolhida é indeterminada: um cliente pode cair na conta de outro ou ficar sem conseguir entrar. | Resolver os duplicados, criar constraint `unique` no e-mail (normalizado em minúsculas) e trocar por `findByEmail`. |
| médio | suspeita | `src/main/java/com/exemplo/loja/controller/AuthController.java:9-10` | Dá para descobrir quais e-mails têm conta | As mensagens são diferentes ("usuario X nao existe" e "senha errada"). Em resposta HTTP, o Boot 3 usa `server.error.include-message=never` por padrão e o `application.properties` não muda isso, então elas não deveriam aparecer, mas ainda vão para o log. Há também diferença de tempo entre "usuário não existe" (sem comparação) e "senha errada". | Responder sempre a mesma mensagem genérica com 401 e fazer a comparação de hash mesmo quando o usuário não existe, para igualar o tempo. |
| médio | confirmado | `src/main/java/com/exemplo/loja/controller/AuthController.java:9-10` | Falha de login responde 500 e grava o e-mail no log | `RuntimeException` sem tratamento cai no handler padrão como 500 e o stack trace vai para o log com o e-mail (dado pessoal). | Lançar `ResponseStatusException(UNAUTHORIZED)` ou `BadCredentialsException` e não pôr o e-mail na mensagem. |
| baixo | confirmado | `src/main/java/com/exemplo/loja/controller/AuthController.java:10` | A comparação de senha não tem tempo constante | `String.equals` para na primeira diferença. Hoje o achado do texto puro é mais grave que este. | Usar `PasswordEncoder.matches` (que já compara em tempo constante) ou `MessageDigest.isEqual`. |
| baixo | confirmado | `src/main/java/com/exemplo/loja/controller/AuthController.java:10` | NPE se a senha do cliente for nula | Não há `@Column(nullable=false)` em `Cliente.java:8`, e `c.getSenha().equals(...)` lança NPE e responde 500. | Pôr `nullable=false` na coluna e tratar senha nula como credencial inválida. |
| baixo | suspeita | `src/main/resources/application.properties:3` | A conexão com o banco não tem credenciais no arquivo nem TLS | A URL é `jdbc:postgresql://localhost:5432/loja`, sem `sslmode` e sem usuário/senha, que provavelmente vêm do ambiente. Não confirmei como é em produção. | Passar as credenciais por variável de ambiente ou secret manager e usar `sslmode=require` fora do localhost. |

### Arquivos alterados (diff)

```diff
(nenhum)
```
