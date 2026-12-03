"""Roda os casos de evals/cases.tsv com `claude -p "/prompt <pedido>"`.

Uso: python3 -I evals/run.py <saida> <versao=pasta-da-skill> [...] [--casos 01,02] [--paralelo 5] [--so-md] [--tsv cases.tsv] [--modelo opus]
Ex.: python3 -I evals/run.py runs/v2.8-regression v28=../skills/prompt

Cada versão ganha um HOME próprio em evals/tmp/home/<versao>/ com só aquela skill instalada.
No .tsv, `\n` no pedido vira quebra de linha (pedidos de várias linhas); uma 4ª coluna (tipo esperado) é ignorada aqui.
O token OAuth vai por variável de ambiente (CLAUDE_CODE_OAUTH_TOKEN); nenhum arquivo de credencial é copiado.
"""
import glob, json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

E = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]
COM_VALOR = ('--casos', '--paralelo', '--tsv', '--modelo')
# effortLevel no settings não vale para o Opus 5.5 (docs model-config); --effort vale para a sessão.
# Um `effort` no frontmatter da skill passa por cima, e a checagem pós-execução acusa.
ESFORCO = 'medium'
# Versão da linha de base: outra versão muda o prompt de sistema e o custo. O binário é compartilhado
# com as sessões do usuário, então DISABLE_AUTOUPDATER só protege estas execuções; a checagem é a trava.
VERSAO = '2.1.332'
# Chama o binário da versão fixada, não o `claude` do PATH (que se atualiza com as sessões do usuário).
# shortcut: o atualizador apaga versões antigas com o tempo; se sumir, mude VERSAO e rode a linha de base de novo.
CLAUDE = os.path.expanduser(f'~/.local/share/claude/versions/{VERSAO}')
if not os.path.exists(CLAUDE):
    sys.exit(f'binário {CLAUDE} não existe: mude VERSAO e rode a linha de base de novo (README)')
opts = {a: args[i + 1] for i, a in enumerate(args) if a in COM_VALOR}
pos = [a for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or args[i - 1] not in COM_VALOR)]
saida = os.path.join(E, pos[0])
versoes = dict(p.split('=', 1) for p in pos[1:])
casos = [l.rstrip('\n').split('\t') for l in open(os.path.join(E, opts.get('--tsv', 'cases.tsv')), encoding='utf-8')]
if '--casos' in opts:
    casos = [c for c in casos if c[0] in opts['--casos'].split(',')]
os.makedirs(os.path.join(saida, 'raw'), exist_ok=True)

LIMPAR = ['CLAUDECODE', 'CLAUDE_CODE_ENTRYPOINT', 'CLAUDE_CODE_SESSION_ID', 'CLAUDE_CODE_CHILD_SESSION',
          'CLAUDE_CODE_MESSAGING_SOCKET', 'CLAUDE_CODE_MESSAGING_TOKEN', 'CLAUDE_PID', 'CLAUDE_EFFORT',
          'CLAUDE_CODE_SESSION_ATTENDED']

for v, src in versoes.items():
    home = os.path.join(E, 'tmp/home', v)
    skill = os.path.join(home, '.claude', 'skills', 'prompt')
    if os.path.isdir(skill):
        shutil.rmtree(skill)  # só a pasta da skill dentro do HOME temporário
    shutil.copytree(os.path.join(E, src), skill)
    json.dump({'model': opts.get('--modelo', 'opus')}, open(os.path.join(home, '.claude', 'settings.json'), 'w'))


def token():
    with open(os.path.expanduser('~/.claude/.credentials.json')) as f:
        return json.load(f)['claudeAiOauth']['accessToken']


def rel(s):
    return s.replace(os.path.join(E, 'fixtures') + '/', '').replace(E + '/', 'evals/')


def roda(job):
    v, (nid, fx, ped) = job[0], job[1][:3]
    env = {k: val for k, val in os.environ.items() if k not in LIMPAR}
    env.update(HOME=os.path.join(E, 'tmp/home', v), CLAUDE_CODE_OAUTH_TOKEN=token(), DISABLE_AUTOUPDATER='1')
    raw = os.path.join(saida, 'raw', f'{v}-{nid}.jsonl')
    with open(raw, 'w') as out, open(raw + '.err', 'w') as err:
        skill_dir = os.path.join(E, 'tmp/home', v, '.claude', 'skills', 'prompt')
        r = subprocess.run([CLAUDE, '-p', f'/prompt {ped}'.rstrip().replace('\\n', '\n'), '--output-format', 'stream-json', '--verbose',
                            '--add-dir', skill_dir, '--effort', ESFORCO],
                           cwd=os.path.join(E, 'fixtures', fx), env=env, stdout=out, stderr=err,
                           stdin=subprocess.DEVNULL, timeout=900)
    return gera_md(v, nid, fx, ped, raw, r.returncode)


def textos(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for val in x.values():
            yield from textos(val)
    elif isinstance(x, list):
        for val in x:
            yield from textos(val)


def skill_carregada(v, sid):
    """Procura na transcrição da sessão (HOME temporário) a 1ª e a última linha do SKILL.md instalado."""
    if not sid:
        return 'sem session_id'
    corpo = open(os.path.join(E, 'tmp/home', v, '.claude', 'skills', 'prompt', 'SKILL.md'), encoding='utf-8').read()
    corpo = corpo.split('---', 2)[2]  # o frontmatter não é injetado
    linhas = [l.strip() for l in corpo.split('\n') if l.strip()]
    primeira, ultima = linhas[0], linhas[-1]
    for proj in glob.glob(os.path.join(E, 'tmp/home', v, '.claude', 'projects', '*', f'{sid}.jsonl')):
        tudo = '\n'.join(t for l in open(proj, encoding='utf-8') for t in textos(json.loads(l)))
        return {(True, True): 'inteira', (True, False): 'PARCIAL (sem a última linha)',
                (False, True): 'PARCIAL (sem a 1ª linha)', (False, False): 'NÃO'}[(primeira in tudo, ultima in tudo)]
    return 'transcrição não encontrada'


def campo(v, sid, chave):
    """Valores de <chave> (\"effort\", \"version\") gravados nas mensagens do assistente na transcrição."""
    vals = set()
    for proj in glob.glob(os.path.join(E, 'tmp/home', v, '.claude', 'projects', '*', f'{sid}.jsonl')) if sid else []:
        for l in open(proj, encoding='utf-8'):
            d = json.loads(l)
            if d.get('type') == 'assistant':
                vals.add(d.get(chave))
    return vals


def gera_md(v, nid, fx, ped, raw, code):
    tools, erros, res, cost, dur, model, sid = [], set(), '', 0.0, 0, [], ''
    for l in open(raw, encoding='utf-8'):
        try:
            d = json.loads(l)
        except ValueError:
            continue
        sid = sid or d.get('session_id') or ''
        m = d.get('message')
        conteudo = m.get('content') if isinstance(m, dict) and isinstance(m.get('content'), list) else []
        if d.get('type') == 'assistant':
            tools += [(c['id'], c['name'], c['input']) for c in conteudo if c.get('type') == 'tool_use']
        erros |= {c['tool_use_id'] for c in conteudo if isinstance(c, dict) and c.get('type') == 'tool_result' and c.get('is_error')}
        if d.get('type') == 'result':
            res, cost, dur = d.get('result') or '', d.get('total_cost_usd') or 0.0, d.get('duration_ms') or 0
            model = list((d.get('modelUsage') or {}).keys())
    ef, ver = campo(v, sid, 'effort'), campo(v, sid, 'version')
    ok = ef == {ESFORCO} and ver == {VERSAO}
    md = [f'# {v}-{nid}', '', f'- pedido: `{ped}`', f'- fixture: {fx}',
          f'- exit: {code} · custo_usd: {cost:.4f} · duracao_s: {dur / 1000:.0f} · modelo: {", ".join(model)}'
          f' · esforco: {", ".join(sorted(map(str, ef))) or "não achado"}'
          f' · versao: {", ".join(sorted(map(str, ver))) or "não achada"}',
          f'- skill_carregada: {skill_carregada(v, sid)}',
          '', '## Chamadas de ferramenta', '']
    md += [f'{i}. {n} {rel(json.dumps(inp, ensure_ascii=False))[:300]}' + (' (erro)' if tid in erros else '')
           for i, (tid, n, inp) in enumerate(tools, 1)] or ['(nenhuma)']
    md += ['', '## Resposta final', '', res, '']
    open(os.path.join(saida, f'{v}-{nid}.md'), 'w', encoding='utf-8').write('\n'.join(md))
    # resposta de limite de uso não vale como execução: parar e esperar a janela (evals/README.md)
    limite = ' LIMITE DE USO?' if re.search(r'hit your .{0,20}limit|usage limit|limite de uso|rate limit', res, re.I) else ''
    return f'{v}-{nid} exit={code} ${cost:.3f}{limite}' + ('' if ok else f' ERRO: esforço {sorted(map(str, ef))} (esperado {ESFORCO}), versão {sorted(map(str, ver))} (esperada {VERSAO})'), ok


if '--so-md' in args:
    for v in versoes:
        for nid, fx, ped, *_ in casos:
            print(gera_md(v, nid, fx, ped, os.path.join(saida, 'raw', f'{v}-{nid}.jsonl'), 0)[0])
    sys.exit()
jobs = [(v, c) for v in versoes for c in casos]
with ThreadPoolExecutor(int(opts.get('--paralelo', 5))) as ex:
    erros = 0
    for linha, ok in ex.map(roda, jobs):
        print(linha, flush=True)
        erros += not ok
print('FIM')
if erros:
    sys.exit(f'{erros} execução(ões) com esforço diferente de {ESFORCO} ou versão diferente de {VERSAO}')
