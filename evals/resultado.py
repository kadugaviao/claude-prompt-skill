"""Teste de resultado (passo 4 de docs/proximos-passos.md): o pedido cru × o prompt que a skill gerou, executados de verdade.

Uso: python3 -I evals/resultado.py <saida> <pasta-das-saidas-da-skill> <versao> <casos> [--tsv validation-cases.tsv]
Ex.: python3 -I evals/resultado.py runs/resultado-v211 runs/v2.12-it1/base-v211/r1 v211 16,18,26,44,50

Para cada caso, copia a fixture duas vezes para tmp/resultado/ e roda o Claude Code sem a skill, com permissões livres
(edição só dentro da cópia e uma lista curta de comandos de leitura e teste; HOME temporário sem skills): uma vez com o pedido cru ("cru"), outra com o bloco `text` que a skill
gerou ("skill"), como se o usuário tivesse respondido "sim". Grava a resposta final e o diff da cópia em <saida>/.
Depois, `cegar` sorteia A/B por caso para o comparador cego (comparador.md).
"""
import json, os, random, re, shutil, subprocess, sys

E = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, E)
args = sys.argv[1:]

if args[0] == 'cegar':  # resultado.py cegar <saida>
    saida = os.path.join(E, args[1])
    random.seed(args[1])
    mapa = {}
    os.makedirs(os.path.join(saida, 'cego'), exist_ok=True)
    for f in sorted(os.listdir(saida)):
        m = re.fullmatch(r'(\d\d)-cru\.md', f)
        if not m:
            continue
        n = m.group(1)
        lados = ['cru', 'skill']
        random.shuffle(lados)
        ped = re.search(r'^- pedido: `(.*)`$', open(os.path.join(saida, f), encoding='utf-8').read(), re.M).group(1)
        partes = [f'# Caso {n}', '', f'Pedido do usuário: `{ped}`', '']
        for letra, lado in zip('AB', lados):
            t = open(os.path.join(saida, f'{n}-{lado}.md'), encoding='utf-8').read()
            partes += [f'## Resultado {letra}', '', t.split('## Resultado', 1)[1].split('\n', 1)[1].strip(), '']
        open(os.path.join(saida, 'cego', f'{n}.md'), 'w', encoding='utf-8').write('\n'.join(partes))
        mapa[n] = dict(zip('AB', lados))
    json.dump(mapa, open(os.path.join(saida, 'cego', 'mapa.json'), 'w'), indent=1)
    print(f'{len(mapa)} casos cegos em {saida}/cego'); sys.exit()

if args[0] == 'placar':  # resultado.py placar <saida>: lê cego/julgamento.json {"NN": {"vencedor": "A"|"B"|"empate", ...}}
    saida = os.path.join(E, args[1], 'cego')
    mapa, jul = json.load(open(os.path.join(saida, 'mapa.json'))), json.load(open(os.path.join(saida, 'julgamento.json')))
    cont = {'skill': 0, 'cru': 0, 'empate': 0}
    for n in sorted(mapa):
        v = jul[n]['vencedor']
        quem = 'empate' if v == 'empate' else mapa[n][v]
        cont[quem] += 1
        print(f'#{n}: {quem}  ({jul[n].get("motivo", "")[:160]})')
    print(f'skill {cont["skill"]} · cru {cont["cru"]} · empate {cont["empate"]}'); sys.exit()

opts = {a: args[i + 1] for i, a in enumerate(args) if a == '--tsv'}
pos = [a for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or args[i - 1] != '--tsv')]
saida, origem, versao, casos = os.path.join(E, pos[0]), os.path.join(E, pos[1]), pos[2], pos[3].split(',')
os.makedirs(os.path.join(saida, 'raw'), exist_ok=True)
# Mesmos binário, versão e esforço do run.py (importá-lo rodaria as execuções dele).
VERSAO, ESFORCO = '2.1.337', 'medium'
CLAUDE = os.path.expanduser(f'~/.local/share/claude-evals/{VERSAO}')
LIMPAR = ['CLAUDECODE', 'CLAUDE_CODE_ENTRYPOINT', 'CLAUDE_CODE_SESSION_ID', 'CLAUDE_CODE_CHILD_SESSION',
          'CLAUDE_CODE_MESSAGING_SOCKET', 'CLAUDE_CODE_MESSAGING_TOKEN', 'CLAUDE_PID', 'CLAUDE_EFFORT',
          'CLAUDE_CODE_SESSION_ATTENDED']
# Edita só dentro da cópia (acceptEdits) e roda só leitura e testes; o resto é negado e o executor segue sem ele.
PERMITIDOS = ['Read', 'Glob', 'Grep', 'Edit', 'Write', 'Bash(ls:*)', 'Bash(cat:*)', 'Bash(head:*)', 'Bash(wc:*)', 'Bash(grep:*)',
              'Bash(git diff:*)', 'Bash(git status:*)', 'Bash(git log:*)', 'Bash(python3 -m pytest:*)', 'Bash(pytest:*)',
              'Bash(uv run pytest:*)', 'Bash(mvn -q test:*)', 'Bash(./mvnw -q test:*)', 'Bash(mvn test:*)']
HOME = os.path.join(E, 'tmp/home/semskill')
os.makedirs(os.path.join(HOME, '.claude'), exist_ok=True)
assert not os.path.exists(os.path.join(HOME, '.claude', 'skills')), 'o HOME do teste de resultado não pode ter skills'
json.dump({'model': 'opus'}, open(os.path.join(HOME, '.claude', 'settings.json'), 'w'))
tsv = {l.split('\t')[0]: l.rstrip('\n').split('\t') for f in ('cases.tsv', 'validation-cases.tsv')
       for l in open(os.path.join(E, f), encoding='utf-8')}


def bloco_text(md):
    """O prompt gerado: o 1º bloco ```text da resposta final da skill."""
    r = md.split('## Resposta final', 1)[1]
    m = re.search(r'```text\n(.*?)\n```', r, re.S)
    return m.group(1) if m else None


def executa(n, lado, texto, fx):
    pasta = os.path.join(E, 'tmp/resultado', os.path.basename(saida), f'{n}-{lado}')
    if os.path.exists(pasta):
        shutil.rmtree(pasta)  # só a cópia temporária deste teste
    shutil.copytree(os.path.join(E, 'fixtures', fx), pasta, symlinks=True)
    git = lambda *a: subprocess.run(['git', '-C', pasta, *a], capture_output=True, text=True).stdout
    if not os.path.isdir(os.path.join(pasta, '.git')):
        git('init', '-q'); git('add', '-A'); git('-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'base', '--allow-empty')
    with open(os.path.expanduser('~/.claude/.credentials.json')) as f:
        tok = json.load(f)['claudeAiOauth']['accessToken']
    env = {k: v for k, v in os.environ.items() if k not in LIMPAR}
    env.update(HOME=HOME, CLAUDE_CODE_OAUTH_TOKEN=tok, DISABLE_AUTOUPDATER='1')
    raw = os.path.join(saida, 'raw', f'{n}-{lado}.jsonl')
    with open(raw, 'w') as out, open(raw + '.err', 'w') as err:
        r = subprocess.run([CLAUDE, '-p', texto, '--output-format', 'stream-json', '--verbose', '--effort', ESFORCO,
                            '--permission-mode', 'acceptEdits', '--allowedTools', *PERMITIDOS, '--max-turns', '30'],
                           cwd=pasta, env=env, stdout=out, stderr=err, stdin=subprocess.DEVNULL, timeout=1200)
    res, custo = '', 0.0
    for l in open(raw, encoding='utf-8'):
        try:
            d = json.loads(l)
        except ValueError:
            continue
        if d.get('type') == 'result':
            res, custo = d.get('result') or '', d.get('total_cost_usd') or 0.0
    git('add', '-A')
    diff = git('diff', '--cached', '--stat') + '\n' + git('diff', '--cached')[:20000]
    md = [f'# {n}-{lado}', '', f'- pedido: `{tsv[n][2]}`', f'- exit: {r.returncode} · custo_usd: {custo:.4f}', '',
          '## Entrada', '', '```', texto, '```', '', '## Resultado', '', '### Resposta final', '', res, '',
          '### Arquivos alterados (diff)', '', '```diff', diff.strip() or '(nenhum)', '```', '']
    open(os.path.join(saida, f'{n}-{lado}.md'), 'w', encoding='utf-8').write('\n'.join(md))
    limite = ' LIMITE DE USO?' if re.search(r'hit your .{0,20}limit|usage limit|limite de uso|rate limit', res, re.I) else ''
    return f'{n}-{lado} exit={r.returncode} ${custo:.3f}{limite}'


from concurrent.futures import ThreadPoolExecutor  # noqa: E402
jobs = []
for n in casos:
    prompt = bloco_text(open(os.path.join(origem, f'{versao}-{n}.md'), encoding='utf-8').read())
    assert prompt, f'{n}: a skill não gerou bloco text (perguntou?)'
    fx, ped = tsv[n][1], tsv[n][2].replace('\\n', '\n')
    jobs += [(n, 'cru', ped, fx), (n, 'skill', prompt, fx)]
with ThreadPoolExecutor(5) as ex:
    for linha in ex.map(lambda j: executa(*j), jobs):
        print(linha, flush=True)
print('FIM')
