"""words.json: metnin kelimeleri + sesteki zamanlari (1. parca ElevenLabs, 2-3 yerel tanima + ara doldurma)"""
import json,re,difflib,subprocess
T='/tmp/claude-0/s/794347308147/scratchpad/kasa/'
P=[l[2:] for l in open('SENARYO.md').read().split('\n') if l.startswith('> ')]
parts=[P[:5],P[5:13],P[13:]]
dur=lambda f:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
N=lambda s:re.sub(r'[^0-9a-zçğıöşü]','',s.replace('İ','i').replace('I','ı').lower())
out=[];off=0
for n,ps in enumerate(parts,1):
    q=' '.join(ps).split(); d=dur(f'nil_{n}_raw.mp3')
    if n==1: q=' '.join(ps).split(); r=json.load(open('words_1.json')); assert [x['text'] for x in r]==q; W=r
    else:
        r=json.load(open(T+f'wh_{n}.json')); a=[N(x) for x in q]; b=[N(x['text']) for x in r]
        t=[None]*len(q)
        for i,j,k in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
            for z in range(k): t[i+z]=(r[j+z]['start'],r[j+z]['end'])
        m=sum(x is not None for x in t); i=0
        while i<len(q):
            if t[i]: i+=1; continue
            j=i
            while j<len(q) and not t[j]: j+=1
            s=t[i-1][1] if i else 0; e=t[j][0] if j<len(q) else d-.1
            L=[len(x)+1 for x in q[i:j]]; c=s
            for z,l in enumerate(L): w=(e-s)*l/sum(L); t[i+z]=(c,c+w*.92); c+=w
            i=j
        W=[dict(text=x,start=s,end=e) for x,(s,e) in zip(q,t)]; print(n,'eslesen',m,'/',len(q))
    assert all(x['end']>=x['start'] and y['start']>=x['start'] for x,y in zip(W,W[1:]))
    out+=[dict(text=x['text'],start=round(x['start']+off,3),end=round(x['end']+off,3)) for x in W]; off+=d+.35
json.dump(out,open('words.json','w'),ensure_ascii=False); print(len(out),'kelime, son',out[-1]['end'])
