**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
Faça `GET /pedidos/999` (id inexistente) responder 404 em vez de 500.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-web`, `-data-jpa` e `-security`.
- `PedidoService.buscar(Long id)` chama `repo.findById(id).orElseThrow()` sem argumento. `PedidoController.buscar` delega a ele e devolve a entidade `Pedido`.
- Não há `@ControllerAdvice` nem classe de exceção no projeto.
- Testes: `spring-boot-starter-test` (JUnit 5) junto com `junit` 4.13.2 e `junit-vintage-engine`. Já existe `PedidoServiceTest`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`, `src/main/resources/application.properties`.

<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>

## Tarefa e escopo
1. Reproduza com um teste que espera 404 para `GET /pedidos/999` e confirme que ele falha.
2. Identifique a causa raiz e aplique a correção mínima.
3. Rode o teste de novo e a suíte inteira.
Fora do escopo: trocar a entidade por DTO no controller, mesmo com o CLAUDE.md pedindo DTOs, porque é outra mudança. Registre isso em Efeitos colaterais.

## Restrições
- Não altere o teste nem fixe valores para ele passar.
- Não adicione abstrações, opções ou configurabilidade não pedidas.
- Os outros endpoints e os casos de sucesso de `/pedidos/{id}` continuam com o comportamento atual.

## Pronto quando
- O teste novo falha antes da correção e passa depois.
- `./mvnw test` passa.

## Autonomia
Pode fazer sem perguntar: editar `PedidoService`, `PedidoController` e testes, e criar classes no pacote `com.exemplo.loja`. · Pergunte antes de: adicionar dependência no `pom.xml` ou mudar a configuração de segurança.
Pare e relate se: o teste não reproduzir o 500; o Spring Security responder 401/403 antes de chegar ao controller; testes existentes já falharem por outro motivo.
Suposições: confirme: o corpo do 404 pode seguir o formato padrão de erro do Spring Boot, sem contrato de payload definido. Confirme: não há outro consumidor que dependa da `NoSuchElementException` vinda de `PedidoService.buscar`. Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

**O que mudou:**
- Acrescentei o que li no projeto: as versões, a falta de `@ControllerAdvice`, a mistura de JUnit 4 e 5, e o Spring Security, que pode bloquear o teste com 401/403.
- Pedi um teste que falha antes e passa depois, com `./mvnw test` como critério de pronto.
- Deixei fora do escopo a troca da entidade por DTO no controller.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
