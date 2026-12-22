**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink
Revise a segurança de `src/main/java/com/exemplo/loja/controller/AuthController.java` (endpoint `POST /auth/login`) e reporte os bugs graves.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-security` no `pom.xml`.
- No momento não há classe de configuração do Spring Security em `src/main/java`.
- O `AuthController` usa o `ClienteRepository` direto, sem camada de service.

## Insumos
Arquivos a ler: `src/main/java/com/exemplo/loja/controller/AuthController.java`, `src/main/java/com/exemplo/loja/repository/ClienteRepository.java`, `src/main/java/com/exemplo/loja/model/Cliente.java`, `src/main/resources/application.properties`, `pom.xml`.

## Tarefa e escopo
Audite o fluxo de login de ponta a ponta: como as credenciais chegam, como a senha é armazenada e comparada, como o token é gerado e se dá para validá-lo, o que as respostas de erro revelam, e se a configuração do Spring Security protege ou expõe o endpoint. Reporte todos os achados com severidade. Separe o que está confirmado do que é suspeita, e investigue antes de afirmar.
Fora do escopo: `PedidoController` e `PedidoService`, exceto se um achado do login afetar esses arquivos (ex.: um token que eles aceitem).

## Restrições
- Não altere código nem arquivos, porque a tarefa é só de leitura.

## Pronto quando
- Cada achado crítico ou alto tem arquivo:linha e evidência tirada do código ou da configuração.
- `git status` continua limpo.

## Autonomia
Suposições: "graves" quer dizer severidade crítica ou alta (confirme:). A aplicação está exposta na rede, não só em uso local (confirme:). Diga se alguma estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, com o motivo em 1 frase.
2. Tabela só com os achados críticos e altos: severidade | arquivo:linha | problema | evidência | sugestão.
3. Outros achados: médios e baixos, uma linha cada, sem deixar nenhum de fora.
4. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Tirei "pensa passo a passo" e virou Esforço alto (`ultrathink`).
- Tirei "URGENTE", porque não traz prazo nem fato para pôr no Contexto.
- "Só os bugs graves" agora quer dizer: crítico e alto em detalhe, e os outros em uma linha cada, para nenhum achado sumir.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
