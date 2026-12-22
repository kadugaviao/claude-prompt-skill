**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto — para executar aqui, rode `/effort xhigh` antes de responder sim

```text
ultrathink

Revise a segurança de `src/main/java/com/exemplo/loja/controller/AuthController.java` e relate os bugs graves.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-security`, `spring-boot-starter-data-jpa` e PostgreSQL.
- O `AuthController` expõe `POST /auth/login`, que recebe `email` e `senha` via `@RequestParam`, busca o cliente com `ClienteRepository.findFirstByEmail` e devolve um `Map` com `token`.
- No repositório não há classe de configuração do Spring Security, nem teste do `AuthController` (o único teste é `PedidoServiceTest`).

## Insumos
Arquivos a ler:
- src/main/java/com/exemplo/loja/controller/AuthController.java
- src/main/java/com/exemplo/loja/model/Cliente.java
- src/main/java/com/exemplo/loja/repository/ClienteRepository.java
- src/main/resources/application.properties
- src/main/java/com/exemplo/loja/controller/PedidoController.java (para ver se e como o token é usado)

## Tarefa e escopo
Avalie o fluxo de login de ponta a ponta. Critérios: armazenamento e comparação de senha, geração e validade do token, vazamento de informação em erros e respostas, enumeração de usuários, força bruta, exposição de credenciais na requisição, configuração do Spring Security e de outros pontos que afetem a autenticação.
Fora do escopo: problemas de outras classes que não afetem a autenticação, porque o alvo é o `AuthController`.

## Restrições
- Não altere código, porque a tarefa é só de leitura.
- Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.

## Pronto quando
- Cada achado crítico ou alto cita arquivo:linha e mostra a evidência no código (ou um cenário de exploração concreto).

## Autonomia
Suposições: "bugs graves" = severidade crítica e alta; os demais achados aparecem resumidos, sem detalhe (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela só com crítico e alto: severidade | arquivo:linha | problema | evidência | sugestão.
3. Outros achados (médio e baixo): uma linha cada, sem omitir nenhum.
4. Suspeitas não confirmadas (até 5).
5. O que manter (até 3).
```

**O que mudou:**
- "pensa passo a passo" virou Esforço alto (`ultrathink`), em vez de ir como instrução no prompt.
- Tirei o "URGENTE", porque o pedido não dá prazo para virar fato no Contexto.
- "só os bugs graves" virou um formato: crítico e alto em detalhe e os demais achados em uma linha cada, para nenhum se perder.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só a parte afetada · "usa o original": executo seu pedido sem a reescrita · não: encerro
