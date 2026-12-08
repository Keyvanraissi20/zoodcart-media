"""2026-12-08 story (F1 dialogue, آنلاین, university lab at night, conference registration + phishing tip). Usage: build_story_kitchen.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_lab.html), font/, aud/<key>_f.wav."""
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
K=['n1','p1','k1','p2','k2','p3','n2']
D={k:dur(k) for k in K}
cues={};E={}
t=0.3; cues['n1']=[t,D['n1']]; E['btn']=t+max(1.4,D['n1']-1.0); t=max(t+D['n1'],E['btn']+0.6)+0.1
E['p1']=t; E['x']=t+0.3; cues['p1']=[t,D['p1']]; t=max(t+D['p1'],E['p1']+1.8)+0.15
E['k1']=t; cues['k1']=[t,D['k1']]; E['r1']=t+0.7; E['r2']=t+0.7+D['k1']*0.25; E['r3']=t+0.7+D['k1']*0.5; t=max(t+D['k1'],E['r3']+1.2)+0.15
E['p2']=t; cues['p2']=[t,D['p2']]; t=max(t+D['p2'],E['p2']+1.8)+0.1
E['k2']=t; cues['k2']=[t,D['k2']]; E['off']=t+max(1.0,D['k2']*0.45); E['pay']=max(E['off']+0.9,t+D['k2']-1.3); t=t+D['k2']+0.1
E['tp']=E['pay']+1.2; E['k']=E['tp']+0.5; t=max(t,E['k']+0.1)
E['p3']=t; cues['p3']=[t,D['p3']]; t=max(t+D['p3'],E['k']+2.2)+0.05
E['cta']=t; cues['n2']=[t+0.15,D['n2']]
total=cues['n2'][0]+D['n2']+0.6
PA={'who':'پرمیس','col':'#E64980'}; KA={'who':'کامیار','col':'#4C6EF5'}
lines={'n1':{'who':'','t':'نیمه‌شب، توی آزمایشگاه...<br>مقاله‌ی پرمیس توی یه کنفرانس خارجی قبول شده!'},
'p1':{**PA,'t':'ثبت‌نام همین امشب تموم می‌شه...<br>ولی کارتم رو قبول نمی‌کنه!'},
'k1':{**KA,'t':'با ویزا کارت زودکارت پرداخت کن!<br>آنلاین می‌خریش و با ریال شارژش می‌کنی.'},
'p2':{**PA,'t':'یه ایمیل هم اومده با لینک پرداخت...<br>همینو بزنم؟'},
'k2':{**KA,'t':'نه! اون لینک مشکوکه.<br>فقط توی سایت رسمی خود کنفرانس پرداخت کن.'},
'p3':{**PA,'t':'پرداخت شد! ثبت‌نامم قطعی شد!'}}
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
