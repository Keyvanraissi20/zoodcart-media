"""2026-12-01 story "hotel" (F3 step-by-step, سفر, hotel reception abroad). Usage: build_story_hotel.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_hotel.html), font/, aud/<key>_f.wav."""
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
K=['n1','m1','m2','c1','m3','n2']
D={k:dur(k) for k in K}
cues={};E={}
t=0.3; cues['n1']=[t,D['n1']]; t=max(t+D['n1'],2.2)+0.15
E['b']=t; cues['m1']=[t,D['m1']]; E['bt']=t+max(1.6,0.45*D['m1']); E['bk']=E['bt']+0.7; E['bp']=E['bk']+0.5; t=max(t+D['m1'],E['bp']+1.4)+0.15
E['w1']=t; cues['m2']=[t,D['m2']]; t=max(t+D['m2'],E['w1']+1.9)+0.15
E['c']=t; cues['c1']=[t,D['c1']]; t+=D['c1']+0.15
E['p']=t; cues['m3']=[t,D['m3']]; E['tap']=t+max(1.0,D['m3']*0.4); E['ok']=max(E['tap']+0.9,t+D['m3']*0.68); t=max(t+D['m3'],E['ok']+1.3)+0.2
E['cta']=t; cues['n2']=[t+0.25,D['n2']]
total=cues['n2'][0]+D['n2']+0.8
MH={'who':'مهسا','col':'#4C6EF5'}; RC={'who':'پذیرش هتل','col':'#862E4D'}
lines={'n1':{'who':'','t':'سفر خارجی داری؟ سه قدم تا<br>پرداخت با ویزا کارت زودکارت!'},
'm1':{**MH,'t':'قدم اول: قبل از سفر، بلیط پروازم رو<br>آنلاین با ویزا کارت زودکارت خریدم.'},
'm2':{**MH,'t':'قدم دوم: کارت رو به<br>اپل‌پی یا گوگل‌پی اضافه کردم.'},
'c1':{**RC,'t':'به هتل خوش اومدید!<br>پرداخت با کارت یا گوشی؟'},
'm3':{**MH,'t':'قدم سوم: با گوشی! نزدیک کارتخوان<br>می‌برم... پرداخت شد!'},
'n2':{'who':'','t':'خرید آنلاین، پرداخت حضوری با گوشی، توی سفر<br>zoodcart.ir'}}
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
