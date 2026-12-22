# Evals da skill /prompt

Como medir uma versão nova da skill de ponta a ponta. A régua está em `cases.md` (15 casos de regressão), `validation-cases.md` (casos #16 a #50 e a regra de aprovação de cada versão) e, quando houver, `holdout-cases.md` (#61 em diante, fechado para quem edita a skill). O histórico está em `results.md` e as decisões no `../docs/spec.md`.

## Pastas
- `cases.md` / `cases.tsv`: os 15 casos de regressão. `validation-cases.md` / `.tsv`: os casos #16 a #60 e a regra de aprovação de cada versão. Os #40–#50 eram o holdout da v2.11 e ficaram públicos depois de usados (D41). `holdout-cases.md` / `.tsv`: o holdout de uma versão, escrito por um subagente que não edita a skill; só ele e os corretores abrem esses arquivos, e o `run.py` recebe só o caminho. Roda uma vez; se a versão reprovar nele, a próxima precisa de um holdout novo. `inbox.md`: pedidos reais do usuário, de onde sai o próximo holdout (seção abaixo). `grader.md`: as instruções do corretor. `results.md`: o histórico.
- `baselines/v2.0/`: a v2.0, base de comparação dos casos de regressão.
- `fixture-sources/skill-v1/`: a primeira versão da skill. Não é usada como skill: o `make_fixtures.sh` a copia para o projeto de teste `skillproj` do caso #15 ("melhore esta skill").
- `runs/<versão>-<conjunto>/`: as saídas de cada rodada (`validation`, `regression`, `session`; as mais antigas têm `round-a`, `baseline-opus` etc.). Cada pasta de aprovação tem um `decisao.md`.
- `fixtures/` e `tmp/`: gerados, fora do git. As fixtures são `spring`, `python`, `skillproj`, `vazio` e `node` (React + TypeScript + Vite + Vitest, pnpm, desde a v2.8).

## Formato dos .tsv
`id`, `fixture`, `pedido` e, opcional, o tipo esperado (nome literal ou `pergunta`), separados por TAB. Num pedido de várias linhas, a quebra vira `\n`. O `check.py` usa a 4ª coluna quando ela existe; senão, o dicionário `ESPERADO`.

## Antes de rodar
- `./make_fixtures.sh` recria os projetos de teste em `fixtures/`, que ficam fora do git. O script recusa rodar se `fixtures/` já existir.
- O `run.py` fixa o esforço (`ESFORCO = 'medium'`) e a versão do Claude Code (`VERSAO`). Ele para com erro se a transcrição registrar outra coisa. O binário é uma cópia em `~/.local/share/claude-evals/<VERSAO>`, fora da pasta que o atualizador limpa: `mkdir -p ~/.local/share/claude-evals && cp ~/.local/share/claude/versions/<VERSAO> ~/.local/share/claude-evals/`. Se mudar `VERSAO`, rode de novo a base (a versão instalada, hoje a v2.7) nos 15 casos e nos públicos × 3, senão a comparação mistura duas versões. Desde a v2.9, a v2.0 (`baselines/v2.0`) não entra mais nas comparações (D32).
- A sessão longa usa um venv com pytest: `python3 -m venv tmp/session/venv && tmp/session/venv/bin/pip install pytest`.
- Escreva a regra de aprovação em `validation-cases.md` antes de rodar, para a régua não mudar depois de ver o resultado.
- Custo de referência (Opus 5.5, preço de tabela): de US$ 0,03 a 0,20 por execução, cerca de US$ 5 numa validação completa. A 1ª repetição de uma versão nova custa mais, porque o corpo novo da skill regrava o cache. O custo de cada execução sai no `rodadas.log`.

## Validação completa de uma versão nova (a regra da v2.8 em diante)
Os comandos rodam de `evals/`. A versão em teste fica em `../skills/prompt` e ganha um nome curto (ex.: `v28`); a base (versão aprovada anterior) sai da tag para `tmp/skill-<tag>/`. Cada rodada fica em `runs/<versão>-<conjunto>`. Rode primeiro um caso só: se a resposta for a mensagem de limite de uso (o `run.py` marca `LIMITE DE USO?`), pare e espere a janela de 5 horas.

```bash
V=v2.9; N=v29; PUB=16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32
mkdir -p tmp/skill-v2.7 && git show v2.7:v2/prompt/SKILL.md > tmp/skill-v2.7/SKILL.md   # a base
# 0. Linha de base na versão atual do Claude Code: a base nos 15 casos e nos públicos × 3 (a v2.0 saiu na v2.9, D32)
# 1. Validação pública: #12 e $PUB × 3 repetições (a base roda igual em runs/$V-baseline-v2.7/)
for r in r1 r2 r3; do
  python3 -I run.py runs/$V-validation/$r $N=../skills/prompt --casos 12 | tee -a runs/$V-validation/rodadas.log
  python3 -I run.py runs/$V-validation/$r $N=../skills/prompt --tsv validation-cases.tsv --casos $PUB | tee -a runs/$V-validation/rodadas.log
  python3 -I check.py runs/$V-validation/$r --json runs/$V-validation/$r/checagem-12.json
  python3 -I check.py runs/$V-validation/$r --tsv validation-cases.tsv --json runs/$V-validation/$r/checagem-val.json
done
# 2. Os 15 casos de regressão, 1 execução
python3 -I run.py runs/$V-regression $N=../skills/prompt | tee -a runs/$V-regression/rodadas.log
python3 -I check.py runs/$V-regression --json runs/$V-regression/checagem.json
# 3. Sessões: a longa (padrao) e as do R15 (ajuste, original, nao); os checks saem em resumo.json
for c in padrao ajuste original nao; do python3 -I session.py runs/$V-session/$c ../skills/prompt --conjunto $c; done
# 4. Só informativo: Sonnet, 1 repetição (nome com sufixo, ex. v28s)
python3 -I run.py runs/$V-sonnet ${N}s=../skills/prompt --modelo sonnet
# 5. Holdout, por último e uma única vez, 2 repetições, versão nova e base
for r in r1 r2; do python3 -I run.py runs/$V-holdout/$r $N=../skills/prompt v27=tmp/skill-v2.7 --tsv holdout-cases.tsv
  python3 -I check.py runs/$V-holdout/$r --tsv holdout-cases.tsv --json runs/$V-holdout/$r/checagem.json; done
# 6. Correção cega dupla: a versão nova e a(s) base(s) na mesma pasta cego/
python3 -I compare.py cegar-reps runs/$V-validation/cego $N=runs/$V-validation:$N v27=runs/$V-baseline-v2.7:v27
python3 -I compare.py cegar-reps runs/$V-regression/cego $N=runs/$V-regression:$N v27=runs/$V-baseline-v2.7-regression:v27
python3 -I compare.py cegar-reps runs/$V-holdout/cego $N=runs/$V-holdout:$N v27=runs/$V-holdout:v27
# corretor A: subagente Sonnet com o texto de grader.md, corrige todas as saídas e grava julgamento.json. Para cada lote
# (até ~30 letras), gere antes a régua do lote: python3 -I compare.py regua <cego> p1 05,06,09 (D43: o corretor não lê as
# réguas inteiras, e escreve trecho só na falha).
# corretor B (D40, seletivo): python3 -I compare.py selecionar-b runs/$V-holdout/cego, e outro subagente corrige só as
# letras de lista-b.txt (as reprovadas por A + a mesma quantidade de aprovadas, sorteadas, em ordem alfabética) e grava
# julgamento-2.json. Só conta a falha marcada pelos dois; como B vê todas as reprovadas por A, o resultado é o mesmo da
# correção dupla completa, com metade do custo. A concordância (compare.py concordancia) passa a cobrir só a lista de B.
# Âncoras (D40): no holdout, cegar-reps ... --ancora runs/<base>/:<versao>:<5 casos> mistura 15 saídas da base já
# corrigidas; a nota delas (saídas que passam, de 15) não pode variar mais de 2 em relação à correção de referência.
# No holdout, não abra os .md das saídas (trazem os pedidos); compare.py titulos holdout-cases.md dá categoria e fixture.
for d in validation regression holdout; do python3 -I compare.py consolidar-reps runs/$V-$d/cego; done
python3 -I compare.py d40 runs/$V-holdout/cego $N v27 <referência das âncoras>
# 7. Revisão humana no padrão do skill-creator (SC = pasta do skill-creator): workspace, benchmark e visualizador
python3 -I compare.py revisao runs/$V-validation/cego runs/$V-validation/revisao/iteration-1
EV=$PWD; (cd $SC && python3 -m scripts.aggregate_benchmark $EV/runs/$V-validation/revisao/iteration-1 --skill-name prompt)
python3 $SC/eval-viewer/generate_review.py runs/$V-validation/revisao/iteration-1 --skill-name prompt \
  --benchmark runs/$V-validation/revisao/iteration-1/benchmark.json --static runs/$V-validation/revisao/revisao.html
# Iterações seguintes: --previous-workspace <iteração anterior>. O feedback.json baixado vai para a pasta do workspace.
```

Para procurar falhas mecânicas, use `check.py ... | grep FALHA`. Um filtro que esconda as linhas com "ok" também esconde uma falha que esteja na mesma linha de um "ok".

## Outras ferramentas
- `cache_stats.py calibrar <versao>` e `cache_stats.py quebrar <pastas>` separam a gravação de cache por origem (ferramentas, sistema, skill, resto).

## Cuidados
- O corretor varia: a mesma saída pode passar numa correção e falhar na outra. Compare sempre a versão nova e a base **na mesma correção cega**, e confie só em diferenças que aparecem em 2 de 3 repetições ou que um script confere (tipo, esforço, modo).
- O `consolidar-reps` precisa da checagem mecânica (`checagem*.json`) em cada pasta de repetição, e conta a correção dupla sozinho quando existe `julgamento-2.json`.
- `tmp/home/` (HOME temporário de cada versão) e `tmp/session/` (cópias de trabalho da sessão longa) ficam fora do git e podem ser apagados depois de uma rodada. Se apagar o `tmp/session/venv`, recrie-o antes da próxima sessão longa.

## Inbox e o próximo holdout (D41)

O `inbox.md` guarda pedidos reais, anotados pelo usuário quando usa o `/prompt` no dia a dia. Quem edita a skill não abre o arquivo: assim o holdout continua sendo novo para a skill.

O `inbox.md`, o `holdout-cases.*` e as pastas `runs/*-holdout/` ficam fora do git (`.gitignore`), porque trazem pedidos reais e o repositório é público. Para começar, copie `inbox.exemplo.md` para `inbox.md`. Depois que o holdout for usado, os casos podem ficar públicos, como os #40–#50, com `git add -f`, depois de anonimizados.

Quando houver pelo menos 10 pedidos, um subagente que não edita a skill:
1. sorteia 10 com semente fixa e registra a semente;
2. adapta cada pedido a uma fixture, mantendo o jeito de pedir e trocando só nomes de arquivos, classes e dados que não existem nela. Se nenhuma fixture servir, propõe uma fixture mínima nova;
3. escreve `holdout-cases.md` / `.tsv` (#61 em diante, com o tipo esperado na 4ª coluna) e os critérios específicos;
4. marca no `inbox.md` os pedidos usados, para não entrarem de novo.

Uma versão nova só é aprovada depois desse holdout. Antes dele, pode rodar nos casos públicos.
