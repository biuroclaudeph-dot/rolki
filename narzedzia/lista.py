#!/usr/bin/env python3
"""Wypisuje niewykorzystane wystąpienia Janusza Kowalskiego (poseł 180) od 2026-01-01.
Użycie: lista.py [ile_znaków_treści]   Pomija wpisy z uzyte.json oznaczone "wyczerpane": true."""
import json,sys,re,html,os,urllib.request as u,datetime as dt,concurrent.futures as c
B='https://api.sejm.gov.pl/sejm/term10/'; K=int(sys.argv[1]) if len(sys.argv)>1 else 700
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','uzyte.json')
U=json.load(open(R)); done={(x['data'],x['num']) for x in U if x.get('wyczerpane')}; part={(x['data'],x['num']) for x in U}
def g(p):
    for _ in range(3):
        try: return u.urlopen(B+p,timeout=60).read().decode()
        except Exception: r=None
    return r
today=dt.date.today().isoformat()
D=[(p['number'],d) for p in json.loads(g('proceedings')) if p['number'] for d in p['dates'] if '2026-01-01'<=d<=today]
def f(a):
    r=g(f'proceedings/{a[0]}/{a[1]}/transcripts')
    return [(a[0],a[1],s) for s in json.loads(r)['statements'] if s.get('memberID')==180 and not s.get('unspoken')] if r else []
with c.ThreadPoolExecutor(6) as ex:
    S=[y for x in ex.map(f,D) for y in x if (y[1],y[2]['num']) not in done]
    T=list(ex.map(lambda y:g(f"proceedings/{y[0]}/{y[1]}/transcripts/{y[2]['num']}") or '',S))
for (p,d,s),t in sorted(zip(S,T),key=lambda z:(z[0][1],z[0][2]['num']),reverse=True):
    t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t))); t=t.split('Poseł Janusz Kowalski:',1)[-1].strip()
    print(f"\n## {d} num={s['num']} {s['startDateTime'][11:]}-{s['endDateTime'][11:]}{' [CZĘŚCIOWO UŻYTE]' if (d,s['num']) in part else ''}\n{t[:K]}")
