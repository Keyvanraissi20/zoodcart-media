"""2026-12-27 story "florist" (F1 dialogue, حضوری, flower shop "Petal & Stem"; same timeline as planet; MIDDLE char = dad has the problem and pays, LEFT = daughter explains). Usage: build_story_florist.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_florist.html), font/, aud/<key>_f.wav."""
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
K=['n1','m1','i1','c1','m2','n2']
D={k:dur(k) for k in K}
cues={};E={}
t=0.3; cues['n1']=[t,D['n1']]; t+=D['n1']+0.15
E['m1']=t; cues['m1']=[t,D['m1']]; t=max(t+D['m1'],E['m1']+2.0)+0.15
E['i1']=t; cues['i1']=[t,D['i1']]; E['w1']=t+min(1.2,D['i1']*0.3); t=max(t+D['i1'],E['w1']+1.8)+0.15
E['p']=t; cues['c1']=[t,D['c1']]; E['tap']=t+max(1.2,D['c1']*0.7); E['ok']=E['tap']+0.9; t=E['ok']+0.35
E['cone']=E['ok']+0.5; E['m2']=t; E['plc']=t; cues['m2']=[t,D['m2']]; t+=D['m2']+0.15
cues['n2']=[t,D['n2']]; E['cta']=t+D['n2']*0.45
total=t+D['n2']+0.8
NZ={'who':'نازنین','col':'#243B6B'}; HO={'who':'بابا هوشنگ','col':'#8B5E3C'}; FL={'who':'گل‌فروش','col':'#2B8A3E'}
lines={'n1':{'who':'','t':'روز فارغ‌التحصیلی، یه دسته‌گل،<br>و کارتی که قبول نمی‌شه!'},
'm1':{**HO,'t':'ای وای نازنین! کارت بانکیم اینجا قبول نمی‌شه!<br>دسته‌گلت چی می‌شه؟'},
'i1':{**NZ,'t':'بابا جون، ویزا کارت زودکارت یادته؟<br>قبل سفر با ریال شارژش کردیم<br>و گذاشتیمش توی گوگل‌پی گوشیت!'},
'c1':{**FL,'t':'گوشی رو بیارید نزدیک کارتخوان، بفرمایید!'},
'm2':{**HO,'t':'پرداخت شد!<br>تقدیم به خانم مهندس!'},
'n2':{'who':'','t':'ویزا کارت زودکارت:<br>آنلاین، حضوری با گوشی، و توی سفر'}}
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
