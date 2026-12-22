**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto (para executar aqui, rode `/effort xhigh` antes de responder sim)

```text
ultrathink
Revise a segurança do endpoint de login em `src/main/java/com/exemplo/loja/controller/AuthController.java` e reporte só os problemas graves.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-security` no `pom.xml`. Entre os arquivos versionados não há classe de configuração do Spring Security.
- `AuthController` expõe `POST /auth/login`. Ele recebe `email` e `senha` via `@RequestParam`, busca o cliente com `ClienteRepository.findFirstByEmail` e devolve um `token` em `Map<String, String>`.

## Insumos
Arquivos a ler:
- src/main/java/com/exemplo/loja/controller/AuthController.java
- src/main/java/com/exemplo/loja/model/Cliente.java
- src/main/java/com/exemplo/loja/repository/ClienteRepository.java
- src/main/resources/application.properties

## Tarefa e escopo
Analise o fluxo de login de ponta a ponta. Cubra a autenticação, o armazenamento e a comparação da senha, a geração e a validade do token, o vazamento de informação nas respostas e nos erros, a exposição de parâmetros sensíveis e a configuração do Spring Security que vale para `/auth/**`.
Fora do escopo: `PedidoController`, `PedidoService` e os problemas de severidade média ou baixa, porque o pedido é só sobre os bugs graves do `AuthController`.

## Restrições
- Não altere código, porque a tarefa é só de leitura.
- Investigue antes de afirmar. Separe o que está confirmado no código do que é suspeita.

## Pronto quando
- Cada achado confirmado tem arquivo:linha e um trecho ou raciocínio que o comprove.
- Cada achado traz uma sugestão concreta de correção.

## Autonomia
Suposições: "grave" quer dizer severidade crítica ou alta (confirme:). A revisão é estática e não roda a aplicação contra um banco (confirme:). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, com o motivo em 1 frase.
2. Tabela: severidade (crítico, alto) | arquivo:linha | problema | evidência | sugestão.
3. Suspeitas graves ainda não confirmadas (até 5).
```

**O que mudou:**
- Tirei "URGENTE". "Pensa passo a passo" virou Esforço alto, com `ultrathink`.
- "Só os bugs graves" virou um filtro de severidade (crítico e alto), deixado em Suposições para você confirmar.
- Acrescentei o contexto das leituras (versões, endpoint) e os arquivos que o executor deve ler.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
