**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto — para executar aqui, rode `/effort xhigh` antes de responder sim

```text
ultrathink

Revise a segurança de `AuthController` e relate os bugs graves.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-security`, `spring-boot-starter-web` e `spring-boot-starter-data-jpa`; banco PostgreSQL.
- `AuthController` expõe um único endpoint, `POST /auth/login`, que recebe `email` e `senha` via `@RequestParam` e devolve um token.
- A árvore de `src/main` não tem classe de configuração do Spring Security.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/AuthController.java`, `src/main/java/com/exemplo/loja/model/Cliente.java`, `src/main/java/com/exemplo/loja/repository/ClienteRepository.java`, `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/main/resources/application.properties`.

## Tarefa e escopo
Audite o fluxo de login: autenticação, armazenamento e comparação de senha, geração e validade do token, mensagens de erro e o que elas expõem, transporte das credenciais, proteção contra força bruta e como o resto da aplicação usa ou ignora o token.
Fora do escopo: problemas de segurança de `PedidoService` e de `Pedido`, a não ser que envolvam a autenticação.

## Restrições
- Não altere código, porque a tarefa é só de leitura.
- Investigue antes de afirmar e separe o que foi confirmado do que é suspeita.

## Pronto quando
- Cada achado crítico ou alto cita arquivo:linha e mostra como seria explorado.

## Autonomia
Suposições: "bugs graves" = severidade crítica ou alta; os demais achados aparecem resumidos, sem omitir nenhum (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela só com crítico e alto: severidade | arquivo:linha | problema | evidência | sugestão.
3. Outros achados (médio e baixo): uma linha cada.
4. Suspeitas não confirmadas (até 5).
5. O que manter (até 3).
```

**O que mudou:**
- Tirei "pensa passo a passo" e virou Esforço alto (`ultrathink`). Tirei "URGENTE" porque não traz prazo concreto.
- "Só os bugs graves" virou crítico e alto em detalhe, com os outros achados em uma linha cada, para nenhum se perder.
- Acrescentei a stack e os arquivos relacionados que o executor deve ler.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
