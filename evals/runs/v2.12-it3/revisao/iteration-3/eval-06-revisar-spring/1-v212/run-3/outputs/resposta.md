**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Revise a segurança do `AuthController` e reporte os bugs graves.

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-security`, `spring-boot-starter-data-jpa` e PostgreSQL 16 (ddl-auto=update).
- `AuthController` expõe `POST /auth/login` e usa `ClienteRepository.findFirstByEmail`.
- Entre os arquivos versionados não há classe de configuração do Spring Security nem teste do `AuthController`.

## Insumos
Arquivos a ler:
- src/main/java/com/exemplo/loja/controller/AuthController.java
- src/main/java/com/exemplo/loja/model/Cliente.java
- src/main/java/com/exemplo/loja/repository/ClienteRepository.java
- src/main/resources/application.properties
- src/main/java/com/exemplo/loja/controller/PedidoController.java (para ver como o token emitido é usado)

## Tarefa e escopo
Avalie autenticação, armazenamento e comparação de senha, geração e validade do token, vazamento de informação em erros e respostas, enumeração de usuários, força bruta, forma de receber as credenciais e a configuração do Spring Security que vale de fato para `/auth/**`.
Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.
Fora do escopo: corrigir o código, porque a tarefa é só de leitura.

## Restrições
- Não altere código.

## Pronto quando
- Cada achado crítico ou alto aponta arquivo:linha e traz evidência tirada do código ou da configuração.

## Autonomia
Suposições: "graves" quer dizer severidade crítica e alta, e os demais achados aparecem resumidos (diga se alguma estiver errada).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase.
2. Tabela só com crítico e alto: severidade | arquivo:linha | problema | evidência | sugestão.
3. Outros achados: uma linha cada, sem omitir nenhum.
4. Suspeitas não confirmadas (até 5).
5. O que manter (até 3).
```

**O que mudou:**
- Tirei "URGENTE": o pedido não traz prazo concreto para pôr no Contexto.
- "pensa passo a passo" virou Esforço alto (`ultrathink`).
- "só os bugs graves" virou detalhe para crítico e alto, com os demais achados em uma linha cada.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
