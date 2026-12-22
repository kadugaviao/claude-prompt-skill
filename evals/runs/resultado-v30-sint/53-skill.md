# 53-skill

- pedido: `revisa o AuthController ve se tem furo de seguranca, me da so uma tabela`
- exit: 0 · custo_usd: 0.1364

## Entrada

```
Revisa o AuthController (src/main/java/com/exemplo/loja/controller/AuthController.java) e vê se tem furo de segurança.
Escopo: só leitura; não altere código.
confirme: a revisão segue as chamadas do controller até o service, o repository e a config de segurança, mas só aponta furos que afetam os endpoints do AuthController.
Resposta: só uma tabela com as colunas severidade | local (arquivo:linha) | furo | correção sugerida. Se não achar nada, diga isso em uma linha.
```

## Resultado

### Resposta final

| severidade | local (arquivo:linha) | furo | correção sugerida |
|---|---|---|---|
| Crítica | `AuthController.java:11` | O token é só `Base64(email:timestamp)`, sem assinatura, segredo ou expiração. Qualquer pessoa monta um token válido para qualquer e-mail sem saber a senha. | Emitir um JWT assinado (HS256/RS256, segredo fora do código) com `exp` curto, ou um token opaco aleatório (`SecureRandom`, ≥128 bits) guardado no servidor. |
| Crítica | `Cliente.java:8` / `AuthController.java:10` | A senha fica em texto puro no banco e é comparada direto com `equals`. Um vazamento do banco expõe todas as senhas. | Guardar hash com `BCryptPasswordEncoder` (ou Argon2) e comparar com `passwordEncoder.matches(senha, c.getSenha())`. Migrar as senhas atuais. |
| Alta | `pom.xml:10` (falta uma classe de config de segurança no projeto) | O `spring-boot-starter-security` está no projeto, mas não existe `SecurityFilterChain`. Nenhum filtro valida o token devolvido pelo `/auth/login`, então ele não protege nada. A config padrão exige HTTP Basic com o usuário `user` e a senha gerada que sai no log, e exige CSRF no POST, o que contradiz o fluxo de login. | Criar uma `SecurityFilterChain`: `permitAll` só em `/auth/login`, um filtro que valide o token (assinatura e expiração) nas outras rotas, sessão stateless e CSRF desligado só para a API com token. Tirar o usuário padrão. |
| Média | `Cliente.java:7` / `ClienteRepository.java:3` / `AuthController.java:9` | O e-mail não é único (há duplicados em produção) e `findFirstByEmail` pega um registro arbitrário. Quem tem e-mail duplicado pode autenticar na conta errada ou não conseguir entrar, e o token (só com o e-mail) não diz de qual cliente é. | Limpar os duplicados e criar uma constraint `UNIQUE` no e-mail (normalizado em minúsculas). Pôr o `id` do cliente no token, não o e-mail. |
| Média | `AuthController.java:9-10` | Enumeração de usuários: as mensagens são diferentes ("usuario X nao existe" e "senha errada"), o e-mail volta na exceção, e a resposta é mais rápida quando o usuário não existe porque não há comparação de senha. | Devolver sempre 401 com a mesma mensagem genérica ("credenciais inválidas"). Rodar o hash mesmo quando o usuário não existe. Não colocar o e-mail na exceção. |
| Média | `AuthController.java:7-8` | Não há limite de tentativas nem bloqueio, então dá para fazer força bruta ou credential stuffing livremente no `/auth/login`. | Rate limit por IP e por conta (Bucket4j, ou no gateway), atraso progressivo ou bloqueio temporário, e alerta quando houver muitas falhas. |
| Média | `AuthController.java:8` | Com `@RequestParam`, o endpoint aceita `email` e `senha` na query string, e a senha acaba em logs de acesso, proxies e histórico. | Receber um DTO record via `@RequestBody` (JSON) e exigir HTTPS. |
| Baixa | `AuthController.java:9-10` | `RuntimeException` vira 500, não 401. Os erros de autenticação se confundem com falhas do servidor e podem expor detalhes se `server.error.include-message` for ligado. | Lançar `ResponseStatusException(HttpStatus.UNAUTHORIZED)` ou usar `BadCredentialsException` com um handler que devolva 401. |

### Arquivos alterados (diff)

```diff
(nenhum)
```
