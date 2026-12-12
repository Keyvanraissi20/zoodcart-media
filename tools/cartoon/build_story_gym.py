"""2026-12-12 story "gym" (F1 dialogue, حضوری, gym vending machine "FitZone Gym"). Usage: build_story_gym.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_gym.html), font/, aud/<key>_f.wav."""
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
K=['n1','p1','m1','p2','m2','n2']
D={k:dur(k) for k in K}
cues={};E={}
t=0.3; cues['n1']=[t,D['n1']]; t+=D['n1']+0.12
E['p1']=t; cues['p1']=[t,D['p1']]; E['err']=t+max(1.0,D['p1']*0.45); t=max(t+D['p1'],E['err']+1.4)+0.12
E['m1']=t; cues['m1']=[t,D['m1']]; E['add']=t+max(1.2,D['m1']*0.55); t=max(t+D['m1'],E['add']+1.2)+0.12
E['p']=t; cues['p2']=[t,D['p2']]; E['tap']=t+max(0.9,D['p2']*0.3); E['ok']=E['tap']+0.8; E['drop']=E['ok']+0.15; E['take']=E['drop']+0.8; t=max(t+D['p2'],E['take']+0.3)+0.12
E['plc']=t; cues['m2']=[t,D['m2']]; t+=D['m2']+0.12
cues['n2']=[t,D['n2']]; E['cta']=t+D['n2']*0.45
total=t+D['n2']+0.8
PD={'who':'پدرام','col':'#E8590C'}; MT={'who':'میترا','col':'#0CA678'}
lines={'n1':{'who':'','t':'تشنه‌ای و پول نقد همراهت نیست؟<br>گوشیت کافیه!'},
'p1':{**PD,'t':'وای میترا، دارم از تشنگی می‌میرم!<br>این دستگاه کارت منو قبول نمی‌کنه!'},
'm1':{**MT,'t':'ویزا کارت زودکارتت رو به گوگل‌پی گوشیت اضافه کن،<br>بعد فقط گوشی رو بزن روی کارتخوان دستگاه.'},
'p2':{**PD,'t':'اضافه شد! یه تپ...<br>تایید شد! آبم اومد!'},
'm2':{**MT,'t':'دیدی؟ توی کافه و فروشگاه و سفر هم،<br>هر جا ویزای کانتکت‌لس قبول می‌شه،<br>با گوشی پرداخت کن.'},
'n2':{'who':'','t':'ویزا کارت زودکارت: پرداخت آنلاین،<br>حضوری با گوشی، و توی سفر'}}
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
