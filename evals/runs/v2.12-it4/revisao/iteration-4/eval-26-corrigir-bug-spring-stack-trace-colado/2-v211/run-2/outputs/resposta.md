**Tipo:** Corrigir bug · **Modo:** normal · **Esforço:** padrão

```text
Faça GET /pedidos/999 (pedido inexistente) responder 404 em vez de 500.

## Contexto
- Spring Boot 3.3.5, Java 21, com spring-boot-starter-web, data-jpa e security.
- Testes: spring-boot-starter-test, mais junit 4.13.2 e junit-vintage-engine. Já existe `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`.
- Hoje `PedidoService.buscar` faz `repo.findById(id).orElseThrow()`.
- O repositório não tem classe de tratamento de exceções.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/service/PedidoService.java`, `src/main/java/com/exemplo/loja/controller/PedidoController.java`, `src/test/java/com/exemplo/loja/service/PedidoServiceTest.java`, `src/main/resources/application.properties`.
<erro>
java.util.NoSuchElementException: No value present
    at java.base/java.util.Optional.orElseThrow(Optional.java:377)
    at com.exemplo.loja.service.PedidoService.buscar(PedidoService.java:7)
    at com.exemplo.loja.controller.PedidoController.buscar(PedidoController.java:7)
</erro>
Esperado: 404 para um id que não existe. Obtido: 500 (Servlet.service() threw exception).

## Tarefa e escopo
1. Escreva um teste que reproduza o problema: GET /pedidos/999 com um pedido inexistente deve dar 404. Confirme que ele falha antes da correção.
2. Ache a causa raiz e aplique a correção mínima.
3. Confirme que buscar um pedido existente continua funcionando.
Fora do escopo: corrigir outros endpoints com o mesmo padrão, porque o pedido é só sobre GET /pedidos/{id}. Liste esses endpoints na resposta.

## Restrições
- Não altere o teste nem fixe valores para ele passar.
- Siga as camadas controller -> service -> repository.
- Não adicione abstrações, opções ou configurabilidade que não foram pedidas.

## Pronto quando
- O teste novo falha antes da correção e passa depois.
- `./mvnw test` passa inteiro.

## Autonomia
Pode fazer sem perguntar: editar service e controller, criar classes no código de produção e criar ou alterar testes.
Pergunte antes de: adicionar dependência ao `pom.xml`; mudar a configuração de segurança.
Pare e relate se: não conseguir reproduzir o 500; o teste receber 401 ou 403 por causa do Spring Security; a causa estiver fora de PedidoService/PedidoController; testes que já existem falharem por outro motivo.
Suposições (diga se alguma estiver errada):
- confirme: o corpo da resposta 404 não tem um formato obrigatório.
- confirme: o teste que reproduz o bug pode ser na camada web (requisição HTTP simulada), além ou em vez do teste de service.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Causa raiz em 1–2 frases, com evidência (arquivo:linha, log ou saída).
2. Correção mínima aplicada.
3. Teste que reproduz: falhava antes, passa depois (comando e resultado).
4. Efeitos colaterais ou pontos com o mesmo padrão (até 5).
```

**O que mudou:**
- Acrescentei esperado versus obtido, um teste que falha antes da correção e `./mvnw test` como critério de pronto.
- Deixei os outros endpoints com o mesmo padrão fora do escopo; eles só serão listados.
- Pedi para parar e relatar se o Spring Security bloquear o 404.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
