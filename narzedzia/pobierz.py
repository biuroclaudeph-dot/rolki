#!/usr/bin/env python3
"""Pobiera wystąpienie z transmisji Sejmu i robi transkrypcję z czasami słów.
Użycie: pobierz.py DATA NUM KATALOG   (np. 2026-12-03 289 /tmp/r1)
Tworzy: raw.mp4, stenogram.txt, slowa.txt, slowa.json, przeglad.jpg"""
import sys,json,re,html,subprocess,urllib.request as u,datetime as dt,wave,os
from zoneinfo import ZoneInfo
B='https://api.sejm.gov.pl/sejm/term10/'
d,num,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; os.makedirs(out,exist_ok=True)
get=lambda p:u.urlopen(B+p,timeout=60).read().decode()
pr=[p['number'] for p in json.loads(get('proceedings')) if p['number'] and d in p['dates']][0]
s=[x for x in json.loads(get(f'proceedings/{pr}/{d}/transcripts'))['statements'] if x['num']==num][0]
assert s['memberID']==180,'to nie jest wystąpienie Janusza Kowalskiego'
t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',get(f'proceedings/{pr}/{d}/transcripts/{num}'))))
open(f'{out}/stenogram.txt','w').write(t)
Z=ZoneInfo('Europe/Warsaw'); ms=lambda x:int(dt.datetime.fromisoformat(x).replace(tzinfo=Z).timestamp()*1000)
a,b=ms(s['startDateTime'])-20000,ms(s['endDateTime'])+20000
v=[x for x in json.loads(get(f'videos/{d}')) if x['type']=='posiedzenie' and ms(x['startDateTime'])<=a+40000 and ms(x['endDateTime'])>=b-40000][0]
link=v['videoLink'].split('?')[0]+f'?start={a}&stop={b}'
r=u.urlopen(link,timeout=60); base=r.geturl(); m=r.read().decode()
best=max(re.findall(r'#EXT-X-STREAM-INF:.*?BANDWIDTH=(\d+).*\n(\S+)',m),key=lambda x:int(x[0]))[1]
src=best if best.startswith('http') else base.split('?')[0].rsplit('/',1)[0]+'/'+best
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-c','copy',f'{out}/raw.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{out}/raw.mp4','-ac','1','-ar','16000',f'{out}/a.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{out}/raw.mp4','-vf','fps=1/4,scale=320:-1,tile=6x10','-frames:v','1',f'{out}/przeglad.jpg'],check=True)
import numpy as np
from faster_whisper import WhisperModel
x=np.frombuffer(wave.open(f'{out}/a.wav').readframes(10**9),dtype=np.int16).astype(np.float32)/32768
g,_=WhisperModel('Systran/faster-whisper-large-v3',device='cpu',compute_type='int8',cpu_threads=os.cpu_count()).transcribe(x,language='pl',word_timestamps=True,beam_size=2,condition_on_previous_text=False)
W=[(round(w.start,2),round(w.end,2),w.word.strip()) for q in g for w in q.words]
json.dump(W,open(f'{out}/slowa.json','w'),ensure_ascii=False)
open(f'{out}/slowa.txt','w').write('\n'.join(f'{p} {k} {w}' for p,k,w in W)); print('OK',len(W),'słów')
