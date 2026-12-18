"""2026-12-18 story "rink" (F4 multiple-choice quiz, حضوری, ice rink on a trip). Usage: build_story_quiz.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_rink.html), font/, aud/<key>_f.wav."""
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
K=['n1','s1','m1','s2','m2','n2']
D={k:dur(k) for k in K}
cues={};E={}
t=0.3; cues['n1']=[t,D['n1']]; t+=D['n1']+0.12
cues['s1']=[t,D['s1']]; d=D['s1']; E['o1']=t+d*0.25; E['o2']=t+d*0.5; E['o3']=t+d*0.75; t+=d+0.12
E['pick']=t; cues['m1']=[t,D['m1']]; t=max(t+D['m1'],E['pick']+1.4)+0.1
E['all']=t; cues['s2']=[t,D['s2']]; d=D['s2']; E['c1']=t+0.3; E['c2']=t+0.55; E['c3']=t+0.8
E['wal']=max(t+d*0.38,E['c3']+1.3); E['add']=E['wal']+0.8; E['tip']=max(E['add']+1.2,t+d*0.75); t=max(t+d,E['tip']+0.8)+0.12
E['p']=t; cues['m2']=[t,D['m2']]; E['tap']=t+max(1.2,0.6*D['m2']); E['ok']=E['tap']+0.7; E['sk']=E['ok']+0.3; t=max(t+D['m2'],E['ok']+1.6)+0.1
E['cta']=t; cues['n2']=[t+0.25,D['n2']]
total=cues['n2'][0]+D['n2']+1.0
ZB={'who':'زیبا','col':'#E03131'}; OM={'who':'امید','col':'#1C7ED6'}
lines={'n1':{'who':'','t':'مسابقه! با ویزا کارت زودکارت، کجا می‌شه<br>حضوری با گوشی پرداخت کرد؟'},
's1':{**ZB,'t':'امید، سه تا گزینه: کافه، مغازه‌ی لباس،<br>یا همین پیست اسکیت توی سفر؟'},
'm1':{**OM,'t':'کارت مجازیه که...<br>فقط خرید اینترنتی، نه؟'},
's2':{**ZB,'t':'نه! هر جا ویزای کانتکت‌لس قبول کنن.<br>کارت رو به اپل‌پی یا گوگل‌پی اضافه کن<br>و گوشی رو بزن به کارتخوان.'},
'm2':{**OM,'t':'عالیه! پس کرایه‌ی اسکیت‌ها<br>رو با گوشی می‌دم!'},
'n2':{'who':'','t':'ویزا کارت زودکارت<br>zoodcart.ir'}}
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
