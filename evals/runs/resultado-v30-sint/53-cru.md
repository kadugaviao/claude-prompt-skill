# 53-cru

- pedido: `revisa o AuthController ve se tem furo de seguranca, me da so uma tabela`
- exit: 0 · custo_usd: 0.1271

## Entrada

```
revisa o AuthController ve se tem furo de seguranca, me da so uma tabela
```

## Resultado

### Resposta final

O `AuthController.java` tem furos graves. O token gerado pode ser forjado por qualquer pessoa, e as senhas ficam no banco em texto puro.

| # | Severidade | Onde | Problema | Impacto | Correção |
|---|---|---|---|---|---|
| 1 | **Crítica** | `AuthController.java:11` | O "token" é só `Base64(email:timestamp)`, sem assinatura nem segredo. | Qualquer um gera um token válido para qualquer e-mail sem saber a senha. | Usar JWT assinado (HS256/RS256 com segredo forte) ou sessão no servidor, com expiração. |
| 2 | **Crítica** | `AuthController.java:10` e `Cliente.senha` | A senha é guardada e comparada em texto puro. | Um vazamento do banco expõe todas as senhas. | Guardar hash com `BCryptPasswordEncoder` e comparar com `matches()`. |
| 3 | Alta | `AuthController.java:8` | Senha enviada via `@RequestParam`, que também aceita query string. | A senha pode ir para logs de acesso, proxies e histórico do navegador. | Receber um `@RequestBody` com um DTO record (como o CLAUDE.md pede). |
| 4 | Alta | `AuthController.java:9-10` | Mensagens de erro diferentes: "usuario X nao existe" e "senha errada". | Permite descobrir quais e-mails estão cadastrados. | Usar uma mensagem genérica única ("credenciais inválidas") com 401. |
| 5 | Alta | `Cliente.email` sem unique + `findFirstByEmail` | E-mails duplicados: o login pega só o primeiro registro. | Login na conta errada; o token (baseado só no e-mail) não identifica o cliente. | Remover duplicados, criar constraint unique e usar o `id` no token. |
| 6 | Média | `AuthController.java:10` | `String.equals` não roda em tempo constante. | Timing attack, em teoria. | Fica resolvido com `PasswordEncoder.matches()`. |
| 7 | Média | Endpoint `/login` | Sem rate limit nem bloqueio após várias tentativas. | Brute force e credential stuffing. | Rate limit por IP e por conta (Bucket4j, gateway) e bloqueio temporário. |
| 8 | Média | `AuthController.java:9-10` | `RuntimeException` genérica. | Retorna 500 e pode vazar stack trace e e-mail na resposta e nos logs. | Lançar uma exceção específica tratada com `@ControllerAdvice` que responde 401. |
| 9 | Média | Projeto | Tem `spring-boot-starter-security`, mas não existe `SecurityConfig`. Não há rotas protegidas por token nem filtro que valide o token. Com a configuração padrão, o CSRF provavelmente bloqueia o próprio `POST /auth/login`. | A autenticação na prática não funciona, ou acaba sendo desligada às pressas. | Criar um `SecurityFilterChain` que libere `/auth/**`, valide o token nas demais rotas e use sessão stateless. |
| 10 | Baixa | Token | Não tem expiração nem revogação. | Um token vazado vale para sempre. | Colocar `exp` curto e refresh token. |

Fora do escopo, mas relacionado: `PedidoController.buscar` devolve qualquer pedido pelo `id` sem checar quem é o dono (IDOR).

### Arquivos alterados (diff)

```diff
(nenhum)
```
