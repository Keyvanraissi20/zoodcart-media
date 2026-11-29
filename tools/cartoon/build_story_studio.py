"""2026-11-29 story "studio" (F2 host, آنلاین). Usage: build_story_trip.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_studio.html), font/, aud/<key>_f.wav."""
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
K=['n1','h1','h2','h3','h4','h5','n2']
D={k:dur(k) for k in K}
cues={};E={}
t=0.25; cues['n1']=[t,D['n1']]; E['no']=t+D['n1']*0.8; t+=D['n1']+0.15
E['h1']=t; cues['h1']=[t,D['h1']]; t+=D['h1']+0.1
for i,k in enumerate(['h2','h3','h4']):
    n=str(i+1); E['p'+n]=t; cues[k]=[t,D[k]]; E['t'+n]=t+max(1.6,D[k]*0.6); E['k'+n]=E['t'+n]+0.8
    t=max(t+D[k],E['k'+n]+(1.8 if n=='3' else 0.6))+0.1
E['q']=t; cues['h5']=[t,D['h5']]; E['q0']=t+0.3; E['q1']=t+D['h5']*0.3; E['q2']=t+D['h5']*0.6; t+=D['h5']+0.15
E['cta']=t; cues['n2']=[t+0.2,D['n2']]
total=cues['n2'][0]+D['n2']+1.0
HK={'who':'یلدا','col':'#E8590C'}
lines={'n1':{'who':'','t':'سه پرداخت خارجی،<br>بدون اینکه از خونه بیرون بری!'},
'h1':{**HK,'t':'سلام، من یلدام! با ویزا کارت مجازی زودکارت،<br>این سه تا رو آنلاین پرداخت کن.'},
'h2':{**HK,'t':'یک: اشتراک موزیک و استریم.<br>اطلاعات کارت رو وارد می‌کنی و تمام!'},
'h3':{**HK,'t':'دو: دامنه و هاست برای سایت شخصیت.'},
'h4':{**HK,'t':'سه: بلیط یه کنفرانس<br>یا رویداد آنلاین خارجی.'},
'h5':{**HK,'t':'همه‌ی کاربرها احراز هویت می‌شن<br>و فاکتور رسمی هم داری.<br>حضوری و توی سفر هم با گوشی کار می‌کنه!'}}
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
