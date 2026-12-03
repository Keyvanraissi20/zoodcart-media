"""2026-12-03 story "city-tap" (F5 montage: bakery/boutique/florist taps, حضوری). Usage: build_story_trip.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_citytap.html), font/, aud/<key>_f.wav."""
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
K=['n1','b1','b2','s1','b3','b4','n2']
D={k:dur(k) for k in K}
cues={};E={}
t=0.3; cues['n1']=[t,D['n1']]; t+=D['n1']+0.15
E['w1']=t; cues['b1']=[t,D['b1']]; t=max(t+D['b1'],E['w1']+2.6)+0.3
E['s1']=t; cues['b2']=[t,D['b2']]; E['tap1']=t+max(1.3,D['b2']*0.62); E['ok1']=E['tap1']+0.8; t=max(t+D['b2'],E['ok1']+0.2)+0.1
cues['s1']=[t,D['s1']]; t+=D['s1']+0.3
E['s2']=t; cues['b3']=[t,D['b3']]; E['tap2']=t+max(1.3,D['b3']*0.6); E['ok2']=E['tap2']+0.8; t=max(t+D['b3'],E['ok2']+0.6)+0.3
E['s3']=t; cues['b4']=[t,D['b4']]; E['tap3']=t+max(1.3,D['b4']*0.35); E['ok3']=E['tap3']+0.8; t=max(t+D['b4'],E['ok3']+0.6)+0.3
E['p4']=t; cues['n2']=[t+0.2,D['n2']]; E['cta']=t+0.2+D['n2']*0.55
total=cues['n2'][0]+D['n2']+1.1
BR={'who':'بردیا','col':'#5C7F3A'}; BK={'who':'نونوا','col':'#E8590C'}
lines={'n1':{'who':'','t':'یه روز خرید با بردیا،<br>فقط با گوشیش!'},
'b1':{**BR,'t':'ویزا کارت زودکارت رو به اپل‌پی اضافه کردم؛<br>حالا کیف پولم همین گوشیه!'},
'b2':{**BR,'t':'صبح، نون و قهوه. گوشی رو<br>نزدیک کارتخوان می‌گیرم... تمام!'},
's1':{**BK,'t':'پرداخت شد،<br>روز خوبی داشته باشی!'},
'b3':{**BR,'t':'ظهر یه کاپشن گرم؛<br>باز هم با یه تپ ساده.'},
'b4':{**BR,'t':'غروب هم یه دسته گل! هرجا ویزای کانتکت‌لس<br>قبول کنن، با گوشی پرداخت می‌کنم.'},
'n2':{'who':'','t':'ویزا کارت زودکارت؛<br>آنلاین، حضوری و توی سفر.'}}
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
