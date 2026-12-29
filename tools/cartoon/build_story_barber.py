"""2026-12-29 story "barber" (F3 step-by-step, آنلاین, barbershop "Sharp & Co": barber explains 3 steps, customer buys a foreign language-app subscription). Usage: build_story_barber.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_barber.html), font/, aud/<key>_f.wav."""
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
K=['n1','a1','a2','c1','a3','n2']
D={k:dur(k) for k in K}
cues={};E={}
t=0.3; cues['n1']=[t,D['n1']]; t=max(t+D['n1'],2.2)+0.15
E['b']=t; cues['a1']=[t,D['a1']]; E['r1']=t+0.9; E['r2']=t+max(1.5,0.55*D['a1']); E['r3']=E['r2']+0.6; t=max(t+D['a1'],E['r3']+0.9)+0.15
E['w1']=t; cues['a2']=[t,D['a2']]; t=max(t+D['a2'],E['w1']+2.9)+0.15
E['c']=t; cues['c1']=[t,D['c1']]; t+=D['c1']+0.15
E['p']=t; cues['a3']=[t,D['a3']]; E['tap']=t+max(1.0,D['a3']*float(os.environ.get('TAPF','0.38'))); E['ok']=max(E['tap']+0.9,t+D['a3']*float(os.environ.get('OKF','0.6'))); t=max(t+D['a3'],E['ok']+1.3)+0.2
E['cta']=t; cues['n2']=[t+0.25,D['n2']]
total=cues['n2'][0]+D['n2']+0.8
AR={'who':'اوستا بهروز','col':'#1E3A5F'}; CS={'who':'پویان','col':'#0B7285'}
lines={'n1':{'who':'','t':'اشتراک اپ خارجی می‌خوای، کارتت قبول نمی‌شه؟<br>اوستا بهروز سه قدمی یادت می‌ده!'},
'a1':{**AR,'t':'قدم اول: از zoodcart.ir ویزا کارت مجازی بگیر؛<br>احراز هویت می‌کنی و با ریال شارژش می‌کنی.'},
'a2':{**AR,'t':'قدم دوم: توی صفحه‌ی پرداخت اپ،<br>مشخصات ویزا کارت رو وارد کن.'},
'c1':{**CS,'t':'یعنی اشتراک اپ زبانم رو همین الان،<br>وسط اصلاح، می‌تونم بخرم؟'},
'a3':{**AR,'t':'قدم سوم: پرداخت رو بزن و... فعال شد!<br>فاکتور رسمی هم صادر می‌شه.'},
'n2':{'who':'','t':'آنلاین، حضوری با گوشی، و توی سفر<br>zoodcart.ir'}}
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
