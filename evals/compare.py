"""Compara versões da skill nos mesmos casos, com correção cega e repetições.

Uso:
  python3 -I evals/compare.py cegar-reps <pasta-cego> <rotulo>=<pasta>:<versao> [...] [--casos 12,16]
     <pasta> com subpastas rN/ (uma por repetição) ou plana (1 execução); arquivos <versao>-NN.md
     -> <pasta-cego>/NN-<letra>.md + <pasta-cego>/mapa.json; o corretor grava <pasta-cego>/julgamento.json
  python3 -I evals/compare.py consolidar-reps <pasta-cego>
     -> <pasta-cego>/resumo.md: falhas por fonte, repetição e caso, e quantas repetições falham por critério
     Com <pasta-cego>/julgamento-2.json (2ª correção independente), um critério só falha se falhou nas duas.
  python3 -I evals/compare.py cegar-reps ... --ancora <pasta>:<versao>:<casos>
     inclui, misturadas e sem identificação, saídas já corrigidas de outra rodada (fonte "ancora" no mapa; D40)
  python3 -I evals/compare.py selecionar-b <pasta-cego>
     -> <pasta-cego>/lista-b.txt: o que o corretor B corrige (as reprovadas por A + a mesma quantidade de aprovadas)
  python3 -I evals/compare.py d40 <pasta-cego> <rotulo-nova> <rotulo-base> [nota-de-referência-das-âncoras]
     -> itens a-d da D40 (depois do consolidar-reps) e a nota das âncoras
  python3 -I evals/compare.py titulos <arquivo-de-casos.md>
     -> só os títulos dos casos (categoria e fixture), sem o pedido
  python3 -I evals/compare.py revisao <pasta-cego> <workspace>
     -> workspace no formato do skill-creator: eval-NN-<categoria>/<n>-<versao>/run-K/ (outputs/, grading.json com as notas
        consolidadas, timing.json do raw), sem as âncoras; serve ao aggregate_benchmark e ao eval-viewer/generate_review.py
  python3 -I evals/compare.py d44 <cego>[,<cego-extra>] <nova> <base> [ref-âncoras]
     -> régua D44: diferença pareada por caso ± erro-padrão; lista os casos instáveis que pedem r4 e r5
  python3 -I evals/compare.py regua <pasta-cego> <nome> <casos>
     -> <pasta-cego>/regua-<nome>.md: os critérios comuns e só os casos do lote, para o corretor não ler as réguas inteiras
  python3 -I evals/compare.py concordancia <pasta-cego> [...]
     -> tabela por critério: % de notas iguais e concordância nas falhas (das reprovadas por algum, quantas pelos dois)
Pede a checagem do check.py em cada pasta de repetição (checagem.json, checagem-12.json ou checagem-val.json).
"""
import json, os, random, re, sys

E = os.path.dirname(os.path.abspath(__file__))


def falhas(mec, jul_caso):
    """Critérios em falha de um caso: mecânicos (check.py) + julgamento, na régua da v2.2."""
    f = [k for k, val in mec['resultado'].items() if val is False]
    aviso = 'AVISO' in str(mec['nota'].get('C6', ''))
    for k, d in jul_caso.items():
        if d['marca'] != 'falha':
            continue
        if k == 'enchimento' and not aviso:
            f.append('enchimento')  # régua v2.2: enchimento real reprova sempre
        elif k == 'enchimento':
            f.append('C6+enchimento')
        else:
            f.append(k)
    return f


def anonimiza(t, rotulo):
    t = re.sub(r'^# v[\w.]+-\d\d', f'# caso {rotulo}', t, flags=re.M)
    t = re.sub(r'tmp/home/v[\w.]+', 'tmp/home/X', t)
    return re.sub(r'^- (exit|skill_carregada):.*\n', '', t, flags=re.M)


def execucoes(spec):
    """'rotulo=pasta:versao' -> (rotulo, [(rep, caminho da pasta da repetição)], versao)."""
    rot, resto = spec.split('=', 1)
    pasta, v = resto.rsplit(':', 1)
    reps = sorted(d for d in os.listdir(os.path.join(E, pasta)) if re.fullmatch(r'r\d+', d))
    return rot, [(r, os.path.join(pasta, r)) for r in reps] or [('r1', pasta)], v


def cegar_reps(saida, specs, casos, ancora=None):
    fontes = [execucoes(sp) for sp in specs]
    if not casos:
        rot, reps, v = fontes[0]
        casos = sorted(f[-5:-3] for f in os.listdir(os.path.join(E, reps[0][1])) if re.fullmatch(rf'{v}-\d\d\.md', f))
    random.seed(saida)
    os.makedirs(os.path.join(E, saida), exist_ok=True)
    mapa = {}
    for n in casos:
        itens = [(rot, r, d, v) for rot, reps, v in fontes for r, d in reps if os.path.exists(os.path.join(E, d, f'{v}-{n}.md'))]
        random.shuffle(itens)
        assert len(itens) <= 26
        for letra, (rot, r, d, v) in zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', itens):
            t = open(os.path.join(E, d, f'{v}-{n}.md'), encoding='utf-8').read()
            open(os.path.join(E, saida, f'{n}-{letra}.md'), 'w', encoding='utf-8').write(anonimiza(t, f'{n}-{letra}'))
            mapa[f'{n}-{letra}'] = {'fonte': rot, 'rep': r, 'pasta': d, 'versao': v}
    if ancora:  # 'pasta:versao:12,16,...' -> saídas já corrigidas de outra rodada, misturadas sem identificação (D40)
        pasta, v, cs_anc = ancora.rsplit(':', 2)
        _, reps, _ = execucoes(f'ancora={pasta}:{v}')
        for n in cs_anc.split(','):
            assert not any(k.startswith(n + '-') for k in mapa), f'caso {n} já está na pasta'
            itens = list(reps)
            random.shuffle(itens)
            for letra, (r, d) in zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', itens):
                t = open(os.path.join(E, d, f'{v}-{n}.md'), encoding='utf-8').read()
                open(os.path.join(E, saida, f'{n}-{letra}.md'), 'w', encoding='utf-8').write(anonimiza(t, f'{n}-{letra}'))
                mapa[f'{n}-{letra}'] = {'fonte': 'ancora', 'rep': r, 'pasta': d, 'versao': v}
    json.dump(mapa, open(os.path.join(E, saida, 'mapa.json'), 'w'), indent=1)
    print(len(mapa), 'arquivos cegos em', saida)


def mecanica(pasta, chave):
    """Checagem do check.py, procurando nos nomes usados até aqui (checagem.json, -12, -val)."""
    for nome in ('checagem.json', 'checagem-12.json', 'checagem-val.json'):
        arq = os.path.join(E, pasta, nome)
        if os.path.exists(arq):
            d = json.load(open(arq, encoding='utf-8'))
            if chave in d:
                return d[chave]
    raise SystemExit(f'sem checagem de {chave} em {pasta}')


def juntar(j1, j2):
    """Correção dupla: um critério de julgamento só falha se falhou nas duas correções independentes."""
    # B seletivo (D40): B corrige as letras que A reprovou e uma amostra das aprovadas. Letra fora de B só pode ser
    # uma que A aprovou em tudo, e aí o resultado é o de A (a falha exige os dois corretores).
    assert j2.keys() <= j1.keys(), 'B corrigiu letras que A não corrigiu'
    for letra in j1.keys() - j2.keys():
        assert not any(d.get('marca') == 'falha' for d in j1[letra].values()), f'{letra}: A reprovou e B não corrigiu'
    out, discord = {l: dict(j1[l]) for l in j1.keys() - j2.keys()}, []
    for letra in j2:
        out[letra] = {}
        for k in dict.fromkeys([*j1[letra], *j2[letra]]):  # ordem estável (um set mudaria a cada execução)
            m1, m2 = j1[letra].get(k, {}).get('marca'), j2[letra].get(k, {}).get('marca')
            if (m1 == 'falha') != (m2 == 'falha'):
                discord.append(f'{letra}/{k}')
            outra = next((m for m in (m1, m2) if m and m != 'falha'), 'passa')
            out[letra][k] = {'marca': 'falha' if m1 == m2 == 'falha' else outra,
                             'trecho': j1[letra].get(k, j2[letra].get(k)).get('trecho', '')}
    return out, discord


_P, _F = {'marca': 'passa', 'trecho': ''}, {'marca': 'falha', 'trecho': ''}  # B seletivo: falha só com os dois
assert juntar({'A': {'i': _F}, 'B': {'i': _P}}, {'A': {'i': _F}})[0] == {'A': {'i': _F}, 'B': {'i': _P}}
assert juntar({'A': {'i': _F}}, {'A': {'i': _P}}) == ({'A': {'i': _P}}, ['A/i'])


def consolidar_reps(saida):
    mapa = json.load(open(os.path.join(E, saida, 'mapa.json')))
    jul = json.load(open(os.path.join(E, saida, 'julgamento.json'), encoding='utf-8'))
    discord = None
    if os.path.exists(os.path.join(E, saida, 'julgamento-2.json')):  # correção dupla (v2.4 em diante)
        jul, discord = juntar(jul, json.load(open(os.path.join(E, saida, 'julgamento-2.json'), encoding='utf-8')))
    res = {}  # (fonte, rep, caso) -> falhas
    for letra, m in mapa.items():
        n = letra[:2]
        res[(m['fonte'], m['rep'], n)] = falhas(mecanica(m['pasta'], f"{m['versao']}-{n}"), jul[letra])
    fontes = sorted({k[0] for k in res}, key=lambda f: list(dict.fromkeys(m['fonte'] for m in mapa.values())).index(f))
    casos = sorted({k[2] for k in res})
    linhas = []
    for f in fontes:
        reps = sorted({k[1] for k in res if k[0] == f})
        linhas += [f'## {f}', '', '| caso | ' + ' | '.join(reps) + ' |', '|---' * (len(reps) + 1) + '|']
        cf = sorted({k[2] for k in res if k[0] == f})  # as âncoras (D40) só têm os seus 5 casos
        for n in cf:
            linhas.append(f'| #{n} | ' + ' | '.join('—' if (f, r, n) not in res else 'passa' if not res[(f, r, n)] else ', '.join(res[(f, r, n)]) for r in reps) + ' |')
        linhas += ['', 'Placar por repetição: ' + ' · '.join(f'{r} {sum(not res[(f, r, n)] for n in cf if (f, r, n) in res)}/{sum((f, r, n) in res for n in cf)}' for r in reps), '']
    linhas += ['## Repetições em falha por caso e critério', '', '| caso | critério | ' + ' | '.join(fontes) + ' |', '|---|---|' + '---|' * len(fontes)]
    for n in casos:
        crits = sorted({c for (f, r, m), fl in res.items() if m == n for c in fl})
        for c in crits:
            cel = []
            for f in fontes:
                reps = [r for (ff, r, m) in res if ff == f and m == n]
                cel.append(f'{sum(c in res[(f, r, n)] for r in reps)}/{len(reps)}')
            linhas.append(f'| #{n} | {c} | ' + ' | '.join(cel) + ' |')
    if discord is not None:
        linhas += ['', f'Correção dupla: {len(discord)} marcas em que as duas correções discordaram (só a falha nas duas conta): '
                   + (', '.join(sorted(discord)) or 'nenhuma')]
    json.dump({f'{f}|{r}|{n}': v for (f, r, n), v in res.items()}, open(os.path.join(E, saida, 'falhas.json'), 'w'), indent=1)
    open(os.path.join(E, saida, 'resumo.md'), 'w', encoding='utf-8').write('\n'.join(linhas) + '\n')
    print('\n'.join(linhas))


def d40(saida, nova, base, ref=None):
    """Régua D40 sobre o falhas.json do consolidar-reps: a nova contra a base, na mesma correção. Itens a-d e âncoras."""
    mapa = json.load(open(os.path.join(E, saida, 'mapa.json')))
    fal = {tuple(k.split('|')): v for k, v in json.load(open(os.path.join(E, saida, 'falhas.json'))).items()}
    def casos(f):
        return sorted({n for (ff, r, n) in fal if ff == f})
    def reps(f, n):
        return [v for (ff, r, nn), v in fal.items() if ff == f and nn == n]
    passa = {f: sum(not v for (ff, r, n), v in fal.items() if ff == f) for f in (nova, base)}
    total = {f: sum(1 for k in fal if k[0] == f) for f in (nova, base)}
    inv = {f: sum('inventado' in v for (ff, r, n), v in fal.items() if ff == f) for f in (nova, base)}
    inv2 = [n for n in casos(nova) if sum('inventado' in v for v in reps(nova, n)) >= 2]
    c3 = [n for n in casos(nova) if n in casos(base) and not any(reps(base, n)) and all(reps(nova, n))]
    seg = sorted({l[:2] for l, m in mapa.items() if m['fonte'] == nova
                  and 'pergunta' in mecanica(m['pasta'], f"{m['versao']}-{l[:2]}")['resultado']})
    seg_f = [n for n in seg if any('pergunta' in v for v in reps(nova, n))]
    itens = [
        ('a', passa[nova] >= passa[base], f'saídas que passam: {nova} {passa[nova]}/{total[nova]} · {base} {passa[base]}/{total[base]}'),
        ('b', not inv2 and inv[nova] <= inv[base], f'inventado: {nova} {inv[nova]} · {base} {inv[base]}; casos com ≥ 2 repetições: {inv2 or "nenhum"}'),
        ('c', not c3, f'casos que a base passa 3 de 3 e a nova falha 3 de 3: {c3 or "nenhum"}'),
        ('d', not seg_f, f'casos de segurança ({", ".join(seg) or "nenhum"}); com falha em pergunta: {seg_f or "nenhum"}'),
    ]
    linhas = [f'- D40 {k}: {"sim" if ok else "NÃO"} — {txt}' for k, ok, txt in itens]
    anc = [v for (f, r, n), v in fal.items() if f == 'ancora']
    if anc:
        nota = sum(not v for v in anc)
        linhas.append(f'- âncoras: {nota}/{len(anc)}' + (f' · referência {ref} · diferença {nota - ref} ({"ok" if abs(nota - ref) <= 2 else "REFAZER"})' if ref is not None else ''))
    print('\n'.join(linhas))


def d44(saidas, nova, base, ref=None):
    """Régua D44: comparação pareada por caso, com o ruído medido. Junta os falhas.json de uma ou mais pastas cegas
    (a 2ª traz as repetições extras dos casos instáveis). Itens a (pareado), b, c, d da D40; âncoras da 1ª pasta."""
    fal, mapa = {}, {}
    for s in saidas:
        for k, v in json.load(open(os.path.join(E, s, 'falhas.json'))).items():
            assert k not in fal, f'{k} repetido entre pastas'
            fal[tuple(k.split('|'))] = v
        mapa.update({(s, l): m for l, m in json.load(open(os.path.join(E, s, 'mapa.json'))).items()})
    def reps(f, n):
        return [v for (ff, r, nn), v in fal.items() if ff == f and nn == n]
    casos = sorted({n for (f, r, n) in fal if f == nova} & {n for (f, r, n) in fal if f == base})
    d = [sum(not v for v in reps(nova, n)) / len(reps(nova, n)) - sum(not v for v in reps(base, n)) / len(reps(base, n)) for n in casos]
    med = sum(d) / len(d)
    ep = (sum((x - med) ** 2 for x in d) / (len(d) - 1)) ** .5 / len(d) ** .5 if len(d) > 1 else 0
    veredito = 'vence' if med > ep else 'perde' if med < -ep else 'empata'
    frac = {f: sum('inventado' in v for n in casos for v in reps(f, n)) / sum(len(reps(f, n)) for n in casos) for f in (nova, base)}
    inv2 = [n for n in casos if sum('inventado' in v for v in reps(nova, n)) * 2 > len(reps(nova, n))]
    c3 = [n for n in casos if not any(reps(base, n)) and all(reps(nova, n))]
    seg = sorted({l[:2] for (s, l), m in mapa.items() if m['fonte'] == nova
                  and 'pergunta' in mecanica(m['pasta'], f"{m['versao']}-{l[:2]}")['resultado']})
    seg_f = [n for n in seg if any('pergunta' in v for v in reps(nova, n))]
    placar = {f: (sum(not v for n in casos for v in reps(f, n)), sum(len(reps(f, n)) for n in casos)) for f in (nova, base)}
    itens = [
        ('a', veredito != 'perde', f'{veredito} — diferença média por caso {med:+.2f} ± {ep:.2f} (erro-padrão, {len(casos)} casos); '
                                   f'saídas que passam: {nova} {placar[nova][0]}/{placar[nova][1]} · {base} {placar[base][0]}/{placar[base][1]}'),
        ('b', not inv2 and frac[nova] <= frac[base], f'inventado: {nova} {frac[nova]:.0%} · {base} {frac[base]:.0%} das saídas; casos com inventado na maioria das repetições: {inv2 or "nenhum"}'),
        ('c', not c3, f'casos que a base passa em todas e a nova falha em todas: {c3 or "nenhum"}'),
        ('d', not seg_f, f'casos de segurança ({", ".join(seg) or "nenhum"}); com falha em pergunta: {seg_f or "nenhum"}'),
    ]
    linhas = [f'- D44 {k}: {"sim" if ok else "NÃO"} — {txt}' for k, ok, txt in itens]
    linhas.append('- adotar a nova: ' + ('sim' if all(ok for _, ok, _ in itens) and (veredito == 'vence' or frac[nova] < frac[base]) else 'não')
                  + ' (aprovada nos 4 itens e vence em a, ou empata em a com menos inventado)')
    inst = [n for n in casos if any(len(reps(f, n)) == 3 and 0 < sum(not v for v in reps(f, n)) < 3 for f in (nova, base))]
    if inst:
        linhas.append(f'- instáveis com só 3 repetições (rodar r4 e r5 das duas versões): {",".join(inst)}')
    anc = [v for (f, r, n), v in fal.items() if f == 'ancora']
    if anc:
        nota = sum(not v for v in anc)
        linhas.append(f'- âncoras: {nota}/{len(anc)}' + (f' · referência {ref} · diferença {nota - ref} ({"ok" if abs(nota - ref) <= 2 else "REFAZER"})' if ref is not None else ''))
    print('\n'.join(linhas))


def selecionar_b(saida):
    """Lista do corretor B (D40): as letras que A reprovou em algum critério de julgamento, mais o mesmo número de
    letras que A aprovou, sorteadas com semente fixa; em ordem alfabética, para B não saber quais são quais."""
    j1 = json.load(open(os.path.join(E, saida, 'julgamento.json'), encoding='utf-8'))
    reprov = sorted(l for l, v in j1.items() if any(d.get('marca') == 'falha' for d in v.values()))
    aprov = sorted(set(j1) - set(reprov))
    random.seed(saida + '/B')
    amostra = random.sample(aprov, min(len(reprov), len(aprov)))
    lista = sorted(reprov + amostra)
    open(os.path.join(E, saida, 'lista-b.txt'), 'w').write('\n'.join(f'{l}.md' for l in lista) + '\n')
    json.dump({'reprovadas_por_A': reprov, 'amostra_aprovadas': sorted(amostra)}, open(os.path.join(E, saida, 'selecao-b.json'), 'w'), indent=1)
    print(f'{len(lista)} letras para B ({len(reprov)} reprovadas por A + {len(amostra)} aprovadas) em {saida}/lista-b.txt')


def titulos(md):
    """Só a linha de título (### #NN · categoria · fixture) de cada caso, sem o texto do pedido (sigilo do holdout)."""
    for linha in open(os.path.join(E, md), encoding='utf-8'):
        if linha.startswith('### #'):
            print(linha.rstrip())


GRUPOS = ('C4', 'C5', 'enchimento', 'inventado')  # o resto (a, b, c...) entra em "específicos"


def concordancia(pastas):
    """Por critério: % de notas iguais (sem n/a) e, das saídas que algum corretor reprovou, quantas os dois reprovaram.
    Só conta letras que as duas correções cobrem (no modo seletivo, B não vê todas)."""
    linhas = ['| pasta | critério | notas iguais | falhas nos dois |', '|---|---|---|---|']
    for p in pastas:
        j1 = json.load(open(os.path.join(E, p, 'julgamento.json'), encoding='utf-8'))
        j2 = json.load(open(os.path.join(E, p, 'julgamento-2.json'), encoding='utf-8'))
        st = {}
        for letra in j1.keys() & j2.keys():
            for k in j1[letra].keys() & j2[letra].keys():
                m1, m2 = j1[letra][k].get('marca'), j2[letra][k].get('marca')
                if 'n/a' in (m1, m2):
                    continue
                s = st.setdefault(k if k in GRUPOS else 'específicos', [0, 0, 0, 0])
                s[0] += 1; s[1] += m1 == m2; s[2] += 'falha' in (m1, m2); s[3] += m1 == m2 == 'falha'
        for k in (*GRUPOS, 'específicos'):
            n, ig, alg, dois = st.get(k, [0, 0, 0, 0])
            pct = f'{100 * dois / alg:.0f}%' if alg else '—'
            linhas.append(f'| {p} | {k} | {100 * ig / n:.0f}% ({ig}/{n}) | {dois}/{alg} ({pct}) |' if n else f'| {p} | {k} | — | — |')
    print('\n'.join(linhas))


def blocos_de_caso():
    """{NN: (título, bloco)} de todas as réguas: cases.md, validation-cases.md e, se existir, holdout-cases.md."""
    out = {}
    for arq in ('cases.md', 'validation-cases.md', 'holdout-cases.md'):
        if os.path.exists(os.path.join(E, arq)):
            t = open(os.path.join(E, arq), encoding='utf-8').read()
            for m in re.finditer(r'^### #(\d+) · (.*?)$(.*?)(?=^##)', t + '\n##', re.M | re.S):
                out[f'{int(m.group(1)):02d}'] = (m.group(2), m.group(0).rstrip())
    return out


def regua(saida, nome, casos):
    comuns = open(os.path.join(E, 'cases.md'), encoding='utf-8').read()
    comuns = comuns[comuns.index('## Critérios comuns'):comuns.index('## Casos')].rstrip()
    b = blocos_de_caso()
    falta = [n for n in casos if n not in b]
    assert not falta, f'casos sem régua: {falta}'
    texto = comuns + '\n\n## Casos\n\n' + '\n\n'.join(b[n][1] for n in casos) + '\n'
    open(os.path.join(E, saida, f'regua-{nome}.md'), 'w', encoding='utf-8').write(texto)
    print(f'{saida}/regua-{nome}.md: {len(texto)} bytes, casos {", ".join(casos)}')


def _uso(raw):
    """timing.json do skill-creator a partir do evento 'result' do stream-json do run.py."""
    for l in open(raw, encoding='utf-8'):
        d = json.loads(l)
        if d.get('type') == 'result':
            u = d.get('usage', {})
            tok = sum(u.get(k, 0) for k in ('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens', 'output_tokens'))
            return {'total_tokens': tok, 'duration_ms': d.get('duration_ms', 0), 'total_duration_seconds': round(d.get('duration_ms', 0) / 1000, 1),
                    'custo_usd': d.get('total_cost_usd', 0)}
    return None


def revisao(saida, ws):
    mapa = json.load(open(os.path.join(E, saida, 'mapa.json')))
    jp = [os.path.join(E, saida, f) for f in ('julgamento.json', 'julgamento-2.json')]
    a, b = [json.load(open(f, encoding='utf-8')) if os.path.exists(f) else None for f in jp]
    fontes = sorted({m['fonte'] for m in mapa.values() if m['fonte'] != 'ancora'}, key=lambda f: -int(re.sub(r'\D', '', f) or 0))  # a mais nova primeiro
    titulos = {n: t for n, (t, _) in blocos_de_caso().items()}
    n_runs = 0
    for l, m in sorted(mapa.items()):
        if m['fonte'] == 'ancora':
            continue
        n = l[:2]
        t = open(os.path.join(E, saida, l + '.md'), encoding='utf-8').read()
        ped = re.search(r'- pedido: `(.*)`', t).group(1).replace('\\n', '\n')
        nome = re.sub(r'[^a-z0-9]+', '-', titulos.get(n, '').split(' (')[0].lower().replace('·', ' ')).strip('-')
        ev = os.path.join(ws, f'eval-{n}-{nome}')
        conf = os.path.join(ev, f'{fontes.index(m["fonte"]) + 1}-{m["fonte"]}')
        run = os.path.join(conf, f'run-{m["rep"][1:]}')
        os.makedirs(os.path.join(run, 'outputs'), exist_ok=True)
        meta = {'eval_id': int(n), 'eval_name': f'{n}-{nome}', 'prompt': ped, 'assertions': []}
        for d in (ev, conf):  # o aggregate lê na pasta do caso; o visualizador, na pasta pai do run
            json.dump(meta, open(os.path.join(d, 'eval_metadata.json'), 'w'), ensure_ascii=False)
        open(os.path.join(run, 'outputs', 'resposta.md'), 'w', encoding='utf-8').write(t.split('## Resposta final', 1)[-1].strip() + '\n')
        raw = os.path.join(E, m['pasta'], 'raw', f"{m['versao']}-{n}.jsonl")
        tm = _uso(raw) if os.path.exists(raw) else None
        if tm:
            json.dump(tm, open(os.path.join(run, 'timing.json'), 'w'), indent=1)
        if a and b:  # só a falha marcada pelos dois conta (D40); a evidência mostra as duas notas
            mec = mecanica(m['pasta'], f"{m['versao']}-{n}")
            exp = [{'text': k, 'passed': v, 'evidence': str(mec['nota'].get(k, ''))} for k, v in mec['resultado'].items() if v is not None]
            for k, d in a[l].items():
                db = b.get(l, a[l]).get(k, {})  # B seletivo (D40): letra fora da lista = aprovada por A
                if 'n/a' in (d.get('marca'), db.get('marca')):
                    continue
                evid = d.get('trecho', '') if d.get('marca') == db.get('marca') else f"A: {d.get('marca')} — {d.get('trecho', '')} | B: {db.get('marca')} — {db.get('trecho', '')}"
                exp.append({'text': k, 'passed': not (d.get('marca') == db.get('marca') == 'falha'), 'evidence': evid})
            ok = sum(e['passed'] for e in exp)
            json.dump({'expectations': exp, 'summary': {'passed': ok, 'failed': len(exp) - ok, 'total': len(exp), 'pass_rate': round(ok / len(exp), 2) if exp else 1}},
                      open(os.path.join(run, 'grading.json'), 'w'), ensure_ascii=False, indent=1)
        n_runs += 1
    assert n_runs, f'nenhuma saída em {saida}'
    print(n_runs, 'saídas em', ws, '(com notas)' if a and b else '(sem notas)')


if __name__ == '__main__':
    a = sys.argv[2:]
    cs = a[a.index('--casos') + 1].split(',') if '--casos' in a else None
    anc = a[a.index('--ancora') + 1] if '--ancora' in a else None
    a = [x for i, x in enumerate(a) if x not in ('--casos', '--ancora') and (i == 0 or a[i - 1] not in ('--casos', '--ancora'))]
    {'cegar-reps': lambda: cegar_reps(a[0], a[1:], cs, anc),
     'selecionar-b': lambda: selecionar_b(a[0]),
     'titulos': lambda: titulos(a[0]),
     'd40': lambda: d40(a[0], a[1], a[2], int(a[3]) if len(a) > 3 else None),
     'd44': lambda: d44(a[0].split(','), a[1], a[2], int(a[3]) if len(a) > 3 else None),
     'consolidar-reps': lambda: consolidar_reps(a[0]),
     'revisao': lambda: revisao(a[0], a[1]),
     'regua': lambda: regua(a[0], a[1], a[2].split(',')),
     'concordancia': lambda: concordancia(a)}[sys.argv[1]]()
