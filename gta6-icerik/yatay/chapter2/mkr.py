import json,subprocess,re,sys
D='/tmp/claude-0/-home-user-slicers/1fb4aaf9-12b8-5cf7-8738-c907c6a2a6f6/scratchpad/ch2y'
exec(open(D+'/mk.py').read().split("cards=")[0])  # secs
FH=700
def sc(lst): return "".join(f"[[s:v:{D}/src/{a}.mp4@{b}@{FH}]]"+c.rstrip()+" " for a,b,c in lst)
hook=[('tacos',72,"[[hook]]{Ci Ti Ey Six'te|GTA 6'da} Starlet Motel'den çıktığın an bazı şeyler sonsuza dek kayboluyor. ")]
cta=[('jay1',496,"[[ov:none]][[cta]]Sen bunlardan kaçını kaçırdın? Yorumlara yaz!")]
R=[('r1',['s1'],"MOTELDEKİ EŞYALAR"),('r2',['s2'],"PARA VE KOLYE"),('r3',['s3'],"LUCIA'NIN GÖREVLERİ"),('r4',['s4'],"MOTELİN İNSANLARI"),
   ('r5',['s5','s6'],"SOYGUNLAR VE TUZAKLAR"),('r6',['s9'],"AKILLI HAMLELER"),('r7',['s7'],"RED DEAD SÜRPRİZİ")]
cut={'s5':(0,12.95)}
for i,(name,ss,title) in enumerate(R,1):
    ins=['-i',f'{D}/v/s0.mp3']; filt=["[0]atrim=0:5.6,asetpts=N/SR/TB,aformat=sample_rates=44100:channel_layouts=mono[h]"]; labs=['[h]']
    k=1
    for s in ss:
        ins+=['-i',f'{D}/v/{s}.mp3']; a,b=cut.get(s,(0,999))
        filt.append(f"aevalsrc=0:d=0.3:s=44100[z{k}]"); labs.append(f'[z{k}]')
        filt.append(f"[{k}]atrim={a}:{b},asetpts=N/SR/TB,aformat=sample_rates=44100:channel_layouts=mono[a{k}]"); labs.append(f'[a{k}]'); k+=1
    ins+=['-i',f'{D}/v/s8.mp3']; filt.append(f"aevalsrc=0:d=0.35:s=44100[zc]"); filt.append(f"[{k}]atrim=7.85,asetpts=N/SR/TB,aformat=sample_rates=44100:channel_layouts=mono[c]"); labs+=['[zc]','[c]']
    filt.append("".join(labs)+f"concat=n={len(labs)}:v=0:a=1[o]")
    out=f'{D}/reels/{name}.mp3'
    subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',";".join(filt),'-map','[o]','-b:a','192k',out],check=True)
    body=[]
    for s in ss: body+=secs[s]
    script=sc(hook)+sc(body)+sc(cta)
    spec={"script":script,"voice_file":out,"tag":f"GTA 6 • CHAPTER 2 #{i}",
      "hook_lines":[["CHAPTER 2'DE KAÇIRMA",[255,222,0]],[title,[255,255,255]]],"hook_until":3.0,
      "cta_lines":["KAÇINI","KAÇIRDIN?"],"cta_sub":"YORUMLARA YAZ","caption_y":1430,"out":f"GTA6_Ch2_Reels_{i}.mp4"}
    import os; os.makedirs(f'{D}/reels/{name}',exist_ok=True)
    json.dump(spec,open(f'{D}/reels/{name}/spec.json','w'),ensure_ascii=False,indent=1)
    print(name, subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out]).decode().strip())
