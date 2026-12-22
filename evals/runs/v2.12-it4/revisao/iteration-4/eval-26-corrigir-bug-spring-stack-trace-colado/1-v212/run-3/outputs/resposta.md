**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
Faça `GET /pedidos/999` (pedido inexistente) responder 404 em vez de 500.

## Contexto
- Spring Boot 3.3.5, Java 21, spring-boot-starter-web, data-jpa e security (há um `AuthController`).
- `PedidoService.buscar` (linha 7) chama `repo.findById(id).orElseThrow()`; `PedidoController.buscar` devolve a entidade `Pedido` direto, sem DTO.
- Testes usam JUnit 4 (`junit-vintage-engine`) com Mockito. `PedidoServiceTest.pedidoInexistente` hoje espera `java.util.NoSuchElementException`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`, `src/main/resources/application.properties`, a configuração de segurança (se existir).
<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>

## Tarefa e escopo
1. Confirme a causa raiz antes de corrigir.
2. Escreva um teste que faça `GET /pedidos/999` e espere 404. Ele tem que falhar antes da correção.
3. Aplique a correção mínima e rode a suíte.
Fora do escopo: trocar a entidade por DTO no controller e mexer nos `itens` LAZY. Isso fica de fora porque é outro problema, mesmo que o CLAUDE.md peça DTOs. Cite em "Efeitos colaterais".

## Restrições
- Não altere testes nem fixe valores só para eles passarem. Exceção: se a correção mudar de propósito o contrato de `PedidoService.buscar`, ajuste `pedidoInexistente` para o novo contrato e explique a mudança.
- Siga as camadas controller -> service -> repository.
- Não adicione abstrações, opções ou configurabilidade que não foram pedidas.

## Pronto quando
- O teste novo de `GET /pedidos/999` recebe 404.
- `./mvnw test` passa inteiro.

## Autonomia
Pode fazer sem perguntar: editar os arquivos de pedido e criar testes. · Pergunte antes de: adicionar uma dependência ao `pom.xml`.
Pare e relate se: o 404 sair como 401/403 por causa do Spring Security; a causa estiver fora de `PedidoService`/`PedidoController`; o teste só rodar com um PostgreSQL de verdade; outro teste já estiver falhando antes da sua mudança.
Suposições: confirme: o teste HTTP pode ser um teste de slice/MockMvc com o repositório mockado, sem banco. Confirme: o corpo da resposta 404 pode seguir o padrão de erro do Spring Boot. Diga se alguma dessas suposições estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

**O que mudou:**
- Acrescentei as versões da stack e o teste atual que espera `NoSuchElementException`. Esse teste vai entrar em conflito com qualquer correção, então deixei uma exceção explícita para ajustá-lo.
- Deixei a troca de entidade por DTO e os `itens` LAZY fora do escopo. Também incluí um ponto de parada caso o Spring Security transforme o 404 em 401/403.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
