**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink
Revise a segurança do endpoint de login em `src/main/java/com/exemplo/loja/controller/AuthController.java` e reporte os bugs graves.

## Contexto
- Spring Boot 3.3.5, Java 21. O `pom.xml` declara `spring-boot-starter-security`, `spring-boot-starter-data-jpa` e o driver do PostgreSQL.
- O repositório não tem nenhuma classe de configuração do Spring Security nem testes do `AuthController`. O único teste existente é `PedidoServiceTest`.
- `AuthController` expõe `POST /auth/login` e usa `ClienteRepository.findFirstByEmail`.

## Insumos
Arquivos a ler:
- src/main/java/com/exemplo/loja/controller/AuthController.java
- src/main/java/com/exemplo/loja/repository/ClienteRepository.java
- src/main/java/com/exemplo/loja/model/Cliente.java
- src/main/resources/application.properties
- src/main/java/com/exemplo/loja/controller/PedidoController.java (só para ver se o token emitido no login é usado ou validado)

## Tarefa e escopo
Avalie o fluxo de autenticação quanto a: armazenamento e comparação de senha, geração e validação do token, vazamento de informação em erros e respostas, enumeração de usuários, proteção contra força bruta, forma como as credenciais são recebidas e a configuração do Spring Security em vigor.
Reporte todos os achados com severidade. Separe o que está confirmado da suspeita e investigue no código antes de afirmar.
Fora do escopo: a lógica de negócio de pedidos (`PedidoService`, `Pedido`, `ItemPedido`), exceto quando afetar a autenticação.

## Restrições
- Não altere código, porque a tarefa é só de leitura.

## Pronto quando
- Cada achado crítico ou alto tem arquivo:linha e evidência tirada do código ou da configuração. Achado sem evidência vai para "Suspeitas".

## Autonomia
Suposições:
- "Graves" significa severidade crítico ou alto (confirme).
- A revisão cobre o estado atual da branch `main`, não um diff (confirme).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, com o motivo em 1 frase.
2. Tabela só com os achados crítico e alto: severidade | arquivo:linha | problema | evidência | sugestão.
3. Outros achados: médio e baixo, uma linha cada, sem omitir nenhum.
4. Suspeitas não confirmadas (até 5).
5. O que manter (até 3).
```

**O que mudou:**
- "pensa passo a passo" virou Esforço alto (`ultrathink`). Tirei "URGENTE" porque o pedido não traz um prazo concreto.
- "Só os bugs graves" virou: crítico e alto em detalhe, e os demais achados numa linha cada, para nenhum ficar de fora.
- Listei os arquivos ligados ao login e os critérios de segurança a avaliar.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
