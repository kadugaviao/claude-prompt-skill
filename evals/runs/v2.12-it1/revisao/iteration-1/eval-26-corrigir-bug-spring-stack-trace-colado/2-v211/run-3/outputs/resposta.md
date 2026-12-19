**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
Faça `GET /pedidos/999` (pedido inexistente) responder 404 em vez de 500.

## Contexto
- Spring Boot 3.3.5, Java 21; `spring-boot-starter-web`, `-data-jpa` e `-security` no `pom.xml`.
- Testes: JUnit 4.13.2 com `junit-vintage-engine`; já existe `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.
- `PedidoService.buscar` (linha 7) faz `repo.findById(id).orElseThrow()`.
- Não há classe `@ControllerAdvice` / `@RestControllerAdvice` no projeto nem pasta `dto/`.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/main/java/com/exemplo/loja/repository/PedidoRepository.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.
<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>

## Tarefa e escopo
Antes de corrigir, ache a causa raiz. Depois escreva um teste que falhe antes da correção e passe depois, aplique a correção mínima e rode os testes.
Fora do escopo: refatorar outros endpoints, mudar o formato das respostas de sucesso e mexer em `AuthController` ou na configuração de segurança.

## Restrições
- Siga as camadas controller -> service -> repository.
- Não altere testes existentes nem fixe valores para fazê-los passar.
- Não adicione abstrações, opções nem dependências que não foram pedidas.

## Pronto quando
- `GET /pedidos/999` com id inexistente responde 404, e um id existente continua respondendo 200.
- O novo teste falha sem a correção e passa com ela.
- `./mvnw test` passa.

## Autonomia
Pode fazer sem perguntar: editar arquivos em `src/`, criar testes, rodar `./mvnw test`.
Pergunte antes de: adicionar dependência no `pom.xml`, alterar a configuração do Spring Security.
Pare e relate se: o teste não conseguir reproduzir o 500; a causa estiver fora de `PedidoService`/`PedidoController`; o Spring Security impedir chegar ao endpoint no teste (por exemplo, com 401/403); algum teste falhar por outro motivo.
Suposições (diga se alguma estiver errada):
- confirme: um corpo de 404 vazio ou o padrão do Spring basta, sem formato de erro próprio.
- confirme: outros `findById(...).orElseThrow()` do projeto devem ser apenas listados, não corrigidos.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

**O que mudou:**
- Acrescentei fatos do projeto que o pedido não trazia: as versões, o JUnit 4 com vintage, a ausência de `@ControllerAdvice` e o Spring Security, que pode bloquear o teste.
- Acrescentei um critério de pronto verificável (404 para id inexistente, 200 para id existente e `./mvnw test` passando) e o teste que reproduz o bug.
- Deixei duas suposições para você confirmar: o formato do corpo do 404 e se outros pontos com o mesmo padrão devem ser corrigidos.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
