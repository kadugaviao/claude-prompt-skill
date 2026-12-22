**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
Faça `GET /pedidos/999` (pedido inexistente) responder 404 em vez de 500.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-web`, `spring-boot-starter-data-jpa` e `spring-boot-starter-security`.
- Testes: `spring-boot-starter-test` junto com `junit` 4.13.2 e `junit-vintage-engine`, então JUnit 4 e 5 convivem no projeto.
- Hoje `PedidoService.buscar` (linha 7) é `repo.findById(id).orElseThrow()`.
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
1. Reproduza o 500 com um teste que chama `GET /pedidos/999` com um id que não existe.
2. Ache a causa raiz antes de corrigir.
3. Aplique a correção mínima para que a resposta seja 404 e o teste passe.
Fora do escopo: mudar a resposta de sucesso (200) de `GET /pedidos/{id}` e mexer em outros endpoints.

## Restrições
- Mantenha as camadas controller -> service -> repository, e o controller recebendo e devolvendo DTOs (records em `dto/`), como define o CLAUDE.md.
- Não altere o teste nem fixe valores só para ele passar.
- Não adicione abstrações, opções ou configurabilidade que não foram pedidas.

## Pronto quando
- Existe um teste que falhava antes da correção e passa depois, confirmando 404 para `GET /pedidos/999`.
- `./mvnw test` passa por completo.

## Autonomia
Pode fazer sem perguntar: editar `PedidoService`, `PedidoController` e os testes; criar classes em `src/main` e `src/test` que a correção pedir.
Pergunte antes de: adicionar dependência no `pom.xml`; mudar configuração de segurança.
Pare e relate se: o 500 não se reproduzir; a causa estiver fora de `PedidoService` e `PedidoController`; a correção exigir mudar o contrato de outros endpoints; testes falharem por outro motivo.
Suposições (diga se alguma estiver errada):
- confirme: o corpo da resposta 404 pode seguir o padrão de erro do Spring Boot, sem formato próprio.
- confirme: outros pedidos inexistentes também devem dar 404, não só o id 999.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

**O que mudou:**
- Acrescentei o que vi no código: versões, a linha 7 de `PedidoService` e o teste que já existe. Também coloquei passos de reproduzir, achar a causa e corrigir, além do critério de pronto com `./mvnw test`.
- Deixei explícito que o controller continua devolvendo DTOs e que é preciso perguntar antes de adicionar dependência ou mexer na segurança.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
