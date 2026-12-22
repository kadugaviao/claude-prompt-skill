**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto (para executar aqui, rode `/effort xhigh` antes de responder sim)

```text
ultrathink

Revise a segurança do `AuthController` (`src/main/java/com/exemplo/loja/controller/AuthController.java`) e reporte os bugs graves.

## Contexto
- Spring Boot 3.3.5, Java 21. O `pom.xml` declara `spring-boot-starter-security`, `spring-boot-starter-data-jpa` e o driver PostgreSQL.
- Entre os arquivos versionados não há nenhuma classe de configuração do Spring Security.
- O `AuthController` expõe `POST /auth/login` e usa `ClienteRepository.findFirstByEmail`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/AuthController.java`, `src/main/java/com/exemplo/loja/model/Cliente.java`, `src/main/java/com/exemplo/loja/repository/ClienteRepository.java`, `src/main/resources/application.properties`, `src/main/java/com/exemplo/loja/controller/PedidoController.java` (para ver se e como o token emitido é usado).

## Tarefa e escopo
Avalie o fluxo de login quanto a: armazenamento e comparação de senha, geração e validade do token, vazamento de informação em mensagens de erro e respostas, enumeração de usuários, exposição de credenciais na requisição, proteção contra força bruta e a configuração efetiva do Spring Security sobre `/auth/**`.
Fora do escopo: correções no código, porque a tarefa é só de leitura; problemas que não sejam de segurança.

## Restrições
- Não altere código.
- Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.

## Pronto quando
- Cada achado crítico ou alto cita arquivo:linha e mostra a evidência no código ou na configuração.

## Autonomia
Suposições: "bugs graves" = severidade crítico e alto; os demais achados aparecem resumidos, sem omitir nenhum (confirme: se quer omitir de vez os médios e baixos). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela só com crítico e alto: severidade | arquivo:linha | problema | evidência | sugestão.
3. Outros achados: médios e baixos, uma linha cada.
4. Suspeitas não confirmadas (até 5).
5. O que manter (até 3).
```

**O que mudou:**
- "pensa passo a passo" foi trocado por Esforço alto (`ultrathink`). Tirei o "URGENTE" porque o pedido não traz prazo concreto que pudesse entrar no Contexto.
- "só os bugs graves" agora significa crítico e alto em detalhe, e os outros achados aparecem numa linha cada, sem omitir nenhum.
- Incluí os arquivos relacionados que o executor deve ler e os critérios de segurança a verificar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
