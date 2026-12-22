**Tipo:** Revisar ou auditar · **Modo:** normal · **Esforço:** alto. Para executar aqui, rode `/effort xhigh` antes de responder sim.

```text
ultrathink

Audite o projeto `fretes` a fundo em busca de erros e diga se ele pode ficar como está ou se precisa de mudanças.

## Contexto
- Pacote `fretes` 0.3.0, Python >=3.12, dependência `requests>=2.32`; dev: `pytest>=8` (testpaths = `tests`).
- Arquivos versionados: `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`, `logs/app.log`, `pyproject.toml`.

## Insumos
Arquivos a ler: `pyproject.toml`, `src/fretes/frete.py`, `src/fretes/relatorio.py`, `tests/test_frete.py`, `logs/app.log`.

## Tarefa e escopo
1. Leia todos os arquivos acima e rode os testes para ver o estado atual.
2. Procure erros nestes critérios: lógica e cálculo (arredondamento, unidades, casos-limite, valores nulos ou negativos), tratamento de erros e exceções, chamadas com `requests` (timeout, status HTTP, retry), segurança (segredos, entrada não validada, dados sensíveis em log), cobertura e qualidade dos testes (o que não é testado, asserções fracas), empacotamento e configuração do `pyproject.toml`, e o que o `logs/app.log` mostra de falhas em execução.
3. Para cada achado, confirme com evidência (linha de código, saída de teste ou trecho de log) antes de afirmar. O que não conseguir confirmar vai para suspeitas.

## Restrições
- Não altere código, testes nem arquivos, porque a tarefa é só de leitura.
- Reporte todos os achados com severidade, separe o confirmado da suspeita e investigue antes de afirmar.

## Pronto quando
- `pytest` (ou `python -m pytest`) foi executado e o resultado consta na resposta.
- Os 5 arquivos listados foram lidos e cada critério do passo 2 foi avaliado.

## Autonomia
Suposições: confirme: a auditoria cobre o projeto inteiro, não só um diff; confirme: `logs/app.log` é log real de execução e vale como evidência; confirme: se faltarem dependências, pode criar um venv local e instalar `.[dev]` para rodar os testes. (Diga se alguma estiver errada.)
Antes de assumir algo fora desta lista, investigue no código.

## Formato da resposta
1. Veredito: APROVAR | APROVAR COM RESSALVAS | PEDIR MUDANÇAS, motivo em 1 frase (responde "posso deixar assim?").
2. Tabela: severidade (crítico, alto, médio, baixo) | arquivo:linha | problema | evidência | sugestão.
3. Suspeitas não confirmadas (até 5).
4. O que manter (até 3).
```

**O que mudou:**
- "de forma profunda" virou esforço alto e uma lista de critérios para auditar.
- "posso deixar assim" virou um veredito no topo da resposta, com três opções.
- Acrescentei o contexto lido do `pyproject.toml`, a lista de arquivos e o requisito de rodar o `pytest` com o resultado na resposta.

Quer que eu execute este prompt agora?
sim: executo · ajuste: reescrevo só o afetado · "usa o original": executo seu pedido sem a reescrita · não: encerro
