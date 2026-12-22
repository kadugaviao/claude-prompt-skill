**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Faça uma revisão de segurança do `AuthController` e detalhe só os problemas graves (crítico e alto).

## Contexto
- Spring Boot 3.3.5, Java 21, com `spring-boot-starter-security`, `spring-boot-starter-data-jpa` e PostgreSQL.
- `AuthController` expõe `POST /auth/login` com `email` e `senha` via `@RequestParam`. Ele busca o cliente com `ClienteRepository.findFirstByEmail` e devolve um `Map` com `token`.
- Os arquivos versionados não têm nenhuma classe de configuração de segurança nem testes para `AuthController`.

## Insumos
Arquivos a ler:
- src/main/java/com/exemplo/loja/controller/AuthController.java
- src/main/java/com/exemplo/loja/model/Cliente.java
- src/main/java/com/exemplo/loja/repository/ClienteRepository.java
- src/main/java/com/exemplo/loja/controller/PedidoController.java (para ver se e como o token é usado)
- src/main/resources/application.properties

## Tarefa e escopo
Avalie o fluxo de login de ponta a ponta: autenticação, armazenamento e comparação de senha, geração e validação do token, mensagens de erro e o que elas expõem, proteção contra força bruta, e como o Spring Security está configurado ou ausente. Siga o token até onde ele é consumido.
Fora do escopo: problemas que não são de segurança (estilo, desempenho, organização em camadas).

## Restrições
- Não altere código, porque a tarefa é só de leitura.
- Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.
- Cite a evidência em arquivo:linha para cada achado confirmado.

## Autonomia
Suposições (diga se alguma estiver errada):
- confirme: o endpoint está exposto na internet (o que pesa na severidade).
- confirme: a severidade segue o impacto e a facilidade de exploração (crítico = conta comprometida ou acesso sem autenticação).
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, com o motivo em 1 frase.
2. Tabela só com crítico e alto: severidade | arquivo:linha | problema | evidência | sugestão.
3. Outros achados (médio e baixo): uma linha cada, sem omitir nenhum.
4. Suspeitas não confirmadas (até 5).
```

**O que mudou:**
- Tirei "URGENTE" e "pensa passo a passo". O primeiro não trazia um prazo concreto. O segundo virou Esforço alto (`ultrathink`).
- "Só os bugs graves" agora significa crítico e alto em detalhe, e os outros achados aparecem em uma linha cada para nenhum ficar escondido.
- Acrescentei a stack lida no `pom.xml` e os arquivos relacionados (`Cliente`, repositório, `PedidoController`, `application.properties`) para quem executar ler.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
