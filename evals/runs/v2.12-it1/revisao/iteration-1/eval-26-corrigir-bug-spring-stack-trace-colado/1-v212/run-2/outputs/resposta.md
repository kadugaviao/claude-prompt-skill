**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
Faça `GET /pedidos/999` (id inexistente) responder 404 em vez de 500.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-web`, `-data-jpa` e `-security`. Testes com `spring-boot-starter-test`, mais JUnit 4.13.2 e `junit-vintage-engine`.
- `PedidoService.buscar(Long id)` faz `repo.findById(id).orElseThrow()`. `PedidoController.buscar` (`@GetMapping("/{id}")`) repassa o retorno do service.
- Os arquivos versionados não têm `@ControllerAdvice` nem handler de exceção.
- Já existe `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`, `src/main/java/com/exemplo/loja/repository/PedidoRepository.java`.
<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>

## Tarefa e escopo
1. Confirme a causa raiz antes de mudar código.
2. Escreva um teste que reproduza o 500 (ou a exceção) para um id inexistente e que falhe antes da correção.
3. Aplique a correção mínima para que um pedido inexistente vire 404. Um pedido existente deve continuar devolvendo 200 com o mesmo corpo.
Fora do escopo: o controller devolver a entidade `Pedido` em vez de um DTO (contraria a convenção do CLAUDE.md) e os itens LAZY, porque o pedido trata só do status HTTP.

## Restrições
- Siga as camadas controller -> service -> repository.
- Não altere testes existentes nem fixe valores para fazê-los passar.
- Não adicione abstrações ou configurabilidade não pedidas.

## Pronto quando
- Um teste automatizado mostra 404 para um id inexistente. Ele falhava antes da correção e passa depois.
- `./mvnw test` passa por inteiro.

## Autonomia
Pode fazer sem perguntar: editar `PedidoService`, `PedidoController`, criar classes de exceção ou handler e criar testes.
Pergunte antes de: adicionar dependência ao `pom.xml`, mexer na configuração do Spring Security.
Pare e relate se: não conseguir reproduzir o erro; a causa estiver fora de `PedidoService`/`PedidoController`; o teste não chegar ao endpoint por causa do Spring Security (401/403); `./mvnw test` já falhar antes da sua mudança por outro motivo.
Suposições (diga se alguma estiver errada):
- confirme: o corpo da resposta 404 pode seguir o padrão de erro do Spring Boot, sem formato próprio.
- confirme: a mesma regra (inexistente → 404) vale para futuros usos de `PedidoService.buscar`, não só para este endpoint.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

**O que mudou:**
- Acrescentei o contexto das leituras: versões, o código atual com `orElseThrow()`, a falta de handler de exceção e o teste que já existe.
- Defini quando está pronto: um teste que falha antes da correção e `./mvnw test`. Também deixei de fora o problema de entidade vs. DTO e adicionei pontos de parada (Spring Security, testes já quebrados).

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
