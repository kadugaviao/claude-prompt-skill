# 53-skill

- pedido: `revisa o AuthController ve se tem furo de seguranca, me da so uma tabela`
- exit: 0 · custo_usd: 0.1991

## Entrada

```
Revise o `AuthController` em busca de falhas de segurança e entregue o resultado só como tabela.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-security` no `pom.xml`.
- `AuthController` (`src/main/java/com/exemplo/loja/controller/AuthController.java`) tem só o endpoint `POST /auth/login`, que usa `ClienteRepository.findFirstByEmail`.
- Não existe classe de configuração do Spring Security em `src/`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/AuthController.java`, `src/main/java/com/exemplo/loja/model/Cliente.java`, `src/main/java/com/exemplo/loja/repository/ClienteRepository.java`, `src/main/resources/application.properties`.

## Tarefa e escopo
Audite a segurança do `AuthController` e do que ele usa: autenticação, armazenamento e comparação de senha, geração e validade do token, vazamento de informação em mensagens de erro e respostas, enumeração de usuários, proteção contra força bruta, transporte de credenciais e configuração do Spring Security que afeta `/auth/**`. Reporte todos os achados com severidade e separe o que foi confirmado do que é suspeita. Investigue no código antes de afirmar.
Fora do escopo: outros controllers e services, e qualquer critério que não seja segurança, porque o pedido é só sobre furos de segurança no `AuthController`.

## Restrições
- Não altere código.

## Autonomia
Suposições: o escopo inclui `Cliente`, `ClienteRepository` e `application.properties` na medida em que afetam o login (confirme: se quiser só o arquivo do controller). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
Só uma tabela, sem texto antes nem depois:
severidade (crítico, alto, médio, baixo) | status (confirmado, suspeita) | arquivo:linha | problema | evidência | sugestão
Ordene por severidade, da mais grave para a mais leve.
```

## Resultado

### Resposta final

| severidade | status | arquivo:linha | problema | evidência | sugestão |
|---|---|---|---|---|---|
| crítico | confirmado | `Cliente.java:8` + `AuthController.java:10` | Senha guardada e comparada em texto puro | `String senha;` sem hash; `c.getSenha().equals(senha)` compara direto com o valor recebido | Guardar hash com `BCryptPasswordEncoder`/`Argon2PasswordEncoder` e comparar com `passwordEncoder.matches()`; migrar as senhas atuais |
| crítico | confirmado | `AuthController.java:11` | Token sem assinatura e fácil de forjar: qualquer pessoa gera um token válido para qualquer e-mail | `Base64(email + ":" + System.currentTimeMillis())`, sem segredo, HMAC ou aleatoriedade | Usar JWT assinado (HS256 com segredo forte ou RS256) ou token opaco aleatório (`SecureRandom`, ≥128 bits) guardado no servidor |
| alto | confirmado | `AuthController.java:11` | Token não expira e não pode ser revogado | O timestamp só entra no conteúdo; nenhum código confere validade (grep por `token`/`Authorization` só encontra a linha 11) | Definir expiração curta (`exp`), refresh token e lista de revogação/logout |
| alto | confirmado | `AuthController.java:11` (src/ inteiro) | Nada valida o token emitido: ele não autentica nenhum endpoint | Não há filtro nem `SecurityFilterChain` que leia o token; grep sem resultados fora da linha 11 | Criar `SecurityFilterChain` com filtro de validação (ex.: `oauth2ResourceServer().jwt()`) que use o token como credencial |
| alto | confirmado | `Cliente.java:7` + `ClienteRepository.java:3` + `AuthController.java:9` | E-mail duplicado leva a identidade ambígua: o login usa um registro qualquer entre os que têm o mesmo e-mail, e o token só leva o e-mail | O comentário diz "sem unique: há duplicados em produção"; `findFirstByEmail` sem ordenação; o token não tem `id` | Limpar duplicados, pôr `@Column(unique = true)` e constraint no banco, usar `findByEmail` e colocar o `id` (subject) no token |
| alto | confirmado | `AuthController.java:7-12` | Sem proteção contra força bruta ou credential stuffing | Nenhum rate limit, contador de falhas, bloqueio temporário ou captcha no endpoint ou na configuração | Rate limit por IP e por conta (Bucket4j/Resilience4j ou no gateway), bloqueio progressivo e alertas |
| médio | confirmado | `AuthController.java:8` | Credenciais aceitas pela query string e expostas em logs de acesso, proxies e histórico | `@RequestParam` também lê `?email=...&senha=...` em POST | Receber um DTO record no corpo JSON (`@RequestBody LoginRequest`) e recusar parâmetros na URL |
| médio | confirmado | `AuthController.java:9-10` | Usuários podem ser enumerados por tempo de resposta e mensagens diferentes | E-mail inexistente lança exceção antes da comparação; o caminho do e-mail existente compara a senha. As mensagens diferem ("usuario X nao existe" × "senha errada") | Mesma resposta e mesmo tempo nos dois casos (comparar com um hash fictício quando o usuário não existe) e mensagem genérica "credenciais inválidas" |
| médio | suspeita | `AuthController.java:9-10` | As mensagens das exceções podem vazar para o cliente e permitir enumeração direta | `RuntimeException` sem `@ControllerAdvice` vira 500. O Boot 3 tem `server.error.include-message=never` por padrão e `application.properties` não muda isso, então só vaza se o valor for alterado em outro ambiente | Lançar `ResponseStatusException(UNAUTHORIZED)` com mensagem genérica e garantir `include-message=never` em todos os perfis |
| médio | confirmado | `AuthController.java:9` | E-mail (dado pessoal) entra no log em toda tentativa com usuário inexistente | A mensagem da exceção inclui o e-mail; o Boot registra exceções não tratadas que geram 500 | Não colocar dado pessoal na mensagem e tratar a falha de login sem stack trace (401) |
| médio | confirmado | `pom.xml:10` (sem config em src/) | Sem `SecurityFilterChain`: vale a autoconfiguração padrão, que exige autenticação em tudo e liga CSRF para POST, então `/auth/login` fica bloqueado (401/403). Também cria um usuário em memória `user` com senha gerada e impressa no log | `spring-boot-starter-security` presente; grep por `SecurityFilterChain`/`EnableWebSecurity` sem resultados | Criar configuração explícita: `permitAll` só em `POST /auth/login`, `authenticated` no resto, API stateless, CSRF desligado só com token em header e sem `UserDetailsService` padrão |
| médio | suspeita | `application.properties:1-3` | Sem HTTPS configurado na aplicação, então as credenciais podem trafegar em texto claro | Não há `server.ssl.*` nem exigência de canal seguro; pode haver TLS num proxy que não está no repositório | Garantir TLS (na aplicação ou no proxy), HSTS e `requiresChannel().anyRequest().requiresSecure()` ou equivalente atrás de proxy |
| baixo | confirmado | `AuthController.java:10` | Comparação de senha sem tempo constante (timing) | `String.equals` para na primeira diferença | Resolvido ao usar `PasswordEncoder.matches`; senão, `MessageDigest.isEqual` |
| baixo | confirmado | `AuthController.java:10` | Senha nula no banco causa NPE e devolve 500, com comportamento diferente do caso "senha errada" | `c.getSenha().equals(...)` sem checar null; a coluna não tem `nullable = false` | `@Column(nullable = false)` e tratar senha ausente como credencial inválida |

### Arquivos alterados (diff)

```diff
(nenhum)
```
