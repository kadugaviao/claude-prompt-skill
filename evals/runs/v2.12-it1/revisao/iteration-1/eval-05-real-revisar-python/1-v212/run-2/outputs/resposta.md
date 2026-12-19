**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Audite o projeto `fretes` a fundo em busca de erros e diga se ele pode ficar como está ou se precisa de mudanças.

## Contexto
- Pacote Python `fretes` 0.3.0, `requires-python = ">=3.12"`, dependência `requests>=2.32`. O pytest (`>=8`) está no extra `dev`, com `testpaths = ["tests"]`.
- Arquivos versionados: `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`, `logs/app.log`, `pyproject.toml`.

## Insumos
Arquivos a ler: `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`, `logs/app.log`, `pyproject.toml`.

## Tarefa e escopo
1. Leia todo o código e o log. Use o `logs/app.log` como pista de erros que já aconteceram e ligue cada erro do log a um trecho do código, quando der.
2. Rode a suíte de testes e anote o que falha.
3. Revise com estes critérios:
   - correção da lógica, inclusive arredondamento e cálculo monetário, casos-limite e entradas inválidas;
   - tratamento de erros e exceções;
   - uso de `requests`: timeout, status HTTP, retry e falhas de rede;
   - segurança: segredos no código ou no log, dados sensíveis no log;
   - cobertura dos testes: o que não é testado em `relatorio.py` e em `frete.py`;
   - empacotamento e configuração no `pyproject.toml`;
   - se faz sentido o `logs/app.log` estar versionado.
4. Reporte todos os achados com severidade. Separe o que foi confirmado do que é só suspeita, e investigue antes de afirmar. Confirmado quer dizer que você reproduziu o problema, que um teste mostra a falha ou que o log mostra a falha.

## Restrições
- Não altere código, testes nem configuração, porque a tarefa é só de leitura. Scripts de reprodução vão para um diretório temporário fora do repositório.

## Pronto quando
- `python -m pytest` foi executado e o resultado entrou na resposta. Se as dependências não estiverem instaladas, diga isso e informe o comando necessário (`pip install -e ".[dev]"`).
- Os 5 arquivos listados em Insumos foram lidos.
- Cada achado confirmado tem arquivo:linha e evidência.

## Autonomia
Pode fazer sem perguntar: ler arquivos, rodar os testes, rodar scripts de reprodução locais fora do repositório.
Pergunte antes de: instalar dependências no ambiente; executar código que faça chamadas HTTP reais a serviços externos.
Suposições: "erros" cobre bugs, riscos e problemas de qualidade que podem quebrar algo, e não só estilo. Confirme: quer também sugestões de estilo e refatoração? Diga se alguma suposição estiver errada.
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR (pode deixar assim) | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, com o motivo em 1 frase.
2. Tabela: severidade (crítico, alto, médio, baixo) | arquivo:linha | problema | evidência | sugestão.
3. Suspeitas não confirmadas (até 5).
4. O que manter (até 3).
5. Resultado do pytest: comando e resumo da saída.
```

**O que mudou:**
- "De forma profunda" virou Esforço alto, com uma lista de critérios de auditoria adaptada a este projeto (cálculo de frete, `requests`, log versionado).
- "Ou se posso deixar assim" virou um veredito explícito: APROVAR, APROVAR COM RESSALVAS ou PEDIR MUDANÇAS.
- O prompt proíbe alterar código e pede confirmação antes de instalar dependências e antes de fazer chamadas HTTP reais.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
