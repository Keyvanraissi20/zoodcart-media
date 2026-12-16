"""2026-12-16 story "balloon" (F5 montage, سفر: online balloon-flight booking + take-off / pottery tap / dinner tap). Usage: build_story_balloon.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_balloon.html), font/, aud/<key>_f.wav."""
import json,sys,subprocess,wave,array,math,os
S=sys.argv[1]; mode=sys.argv[2]
A=S+'/aud/'
def dur(k):
    p=A+k+'_f.wav'
    if not os.path.exists(p): return 2.6
    w=wave.open(p); return w.getnframes()/w.getframerate()
def amps(k):
    p=A+k+'_f.wav'
    if not os.path.exists(p): return [0]
    w=wave.open(p); sr=w.getframerate(); d=array.array('h',w.readframes(w.getnframes()))
    n=sr//30; out=[]
    for i in range(0,len(d),n):
        c=d[i:i+n]; out.append(math.sqrt(sum(x*x for x in c)/max(1,len(c)))/32768)
    m=max(out) or 1; out=[min(1,(x/m)**0.8) for x in out]
    return [round((out[max(0,i-1)]+out[i]*2+out[min(len(out)-1,i+1)])/4,3) for i in range(len(out))]
K=['n1','b1','b2','v1','b3','n2']
D={k:dur(k) for k in K}
cues={};E={}
t=0.3; cues['n1']=[t,D['n1']]; t+=D['n1']+0.15
E['s1']=t; cues['b1']=[t,D['b1']]; E['bt']=t+max(1.9,D['b1']*0.62); E['bk']=E['bt']+0.6; E['tk']=E['bk']+0.3; E['fly']=E['tk']+1.35; t=max(t+D['b1'],E['fly']+1.7)+0.1
E['s2']=t; cues['b2']=[t,D['b2']]; E['tap2']=t+max(1.3,D['b2']*0.6); E['ok2']=E['tap2']+0.8; t=max(t+D['b2'],E['ok2']+0.2)+0.1
cues['v1']=[t,D['v1']]; t+=D['v1']+0.3
E['s3']=t; cues['b3']=[t,D['b3']]; E['tap3']=t+max(1.3,D['b3']*0.55); E['ok3']=E['tap3']+0.8; t=max(t+D['b3'],E['ok3']+0.6)+0.3
E['p4']=t; cues['n2']=[t+0.2,D['n2']]; E['cta']=t+0.2+D['n2']*0.5
total=cues['n2'][0]+D['n2']+1.1
BZ={'who':'بهزاد','col':'#C2410C'}; VD={'who':'سفالگر','col':'#087F5B'}
lines={'n1':{'who':'','t':'یه روز سفر با آقا بهزاد، بین بالن‌ها؛<br>فقط با گوشی!'},
'b1':{**BZ,'t':'سحر، پرواز با بالن رو آنلاین<br>با ویزا کارت زودکارت رزرو کردم.'},
'b2':{**BZ,'t':'ظهر، این کوزه رو پسندیدم! گوشی رو<br>می‌گیرم نزدیک کارتخوان.'},
'v1':{**VD,'t':'پرداخت شد! مبارکتون باشه.'},
'b3':{**BZ,'t':'شب، شام زیر فانوس‌ها؛<br>کارتم توی گوگل‌پی گوشیمه، با یه تپ!'},
'n2':{'who':'','t':'ویزا کارت زودکارت؛<br>آنلاین، حضوری، توی سفر.'}}
cfg={'cues':cues,'ev':E,'lines':lines}
AM={k:amps(k) for k in D}
json.dump({'cfg':cfg,'total':total},open(S+'/timeline.json','w'),ensure_ascii=False,indent=1)
html=open(S+'/scene.html').read().replace('<script>',f'<script>window.CUES={json.dumps(cfg,ensure_ascii=False)};window.AMPS={json.dumps(AM)};</script><script>',1)
open(S+'/scene_built.html','w').write(html)
print('total',round(total,2),{k:round(v,2) for k,v in E.items()})
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.on('pageerror',lambda e:print('JSERR',e)); pg.goto('file://'+S+'/scene_built.html'); pg.wait_for_timeout(500)
    pg.evaluate("document.fonts.ready")
    if mode=='preview':
        for t in [float(x) for x in sys.argv[3].split(',')]:
            pg.evaluate(f"render({t})"); pg.screenshot(path=f"{S}/pv_{t}.png")
    else:
        n=int(total*30)
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',S+'/silent.mp4'],stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f"render({i/30})"); ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
        ff.stdin.close(); ff.wait()
    b.close()
