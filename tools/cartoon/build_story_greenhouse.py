"""2026-12-23 story "greenhouse" (F4 multiple-choice quiz, آنلاین, rooftop greenhouse; same timeline as the 2026-12-05 quiz story). 2026-12-05 story (F4 multiple-choice quiz, آنلاین, balcony). Usage: build_story_quiz.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_quiz.html), font/, aud/<key>_f.wav."""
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
t=0.3; cues['n1']=[t,D['n1']]; t+=D['n1']+0.15
cues['s1']=[t,D['s1']]; d=D['s1']; E['o1']=t+d*0.28; E['o2']=t+d*0.55; E['o3']=t+d*0.78; t+=d+0.15
E['pick']=t; cues['m1']=[t,D['m1']]; t=max(t+D['m1'],E['pick']+1.4)+0.1
E['all']=t; cues['s2']=[t,D['s2']]; d=D['s2']; E['c1']=t+0.3; E['c2']=t+0.55; E['c3']=t+0.8
E['how']=max(t+d*0.3,E['c3']+1.2); E['h1']=E['how']+0.4; E['h2']=max(E['h1']+0.7,t+d*0.6); E['h3']=max(E['h2']+0.7,t+d*0.8); t=max(t+d,E['h3']+0.8)+0.15
E['p']=t; cues['m2']=[t,D['m2']]; E['tp']=t+1.7; E['k']=E['tp']+0.6; E['pass']=E['k']+0.4; t=max(t+D['m2'],E['pass']+1.6)+0.1
E['cta']=t; cues['n2']=[t+0.25,D['n2']]
total=cues['n2'][0]+D['n2']+1.0
SH={'who':'بردیا','col':'#2F9E44'}; SA={'who':'گلناز','col':'#E8590C'}
lines={'n1':{'who':'','t':'مسابقه! کدوم یکی رو می‌شه آنلاین<br>با ویزا کارت زودکارت پرداخت کرد؟'},
's1':{**SH,'t':'گلناز، سه تا گزینه: اشتراک هوش مصنوعی،<br>دامنه‌ی سایت، یا گیفت کارت بین‌المللی<br>برای دوستت؟'},
'm1':{**SA,'t':'اممم... فقط اشتراک هوش مصنوعی؟'},
's2':{**SH,'t':'نه، هر سه‌تاش! ویزا کارت زودکارت رو<br>با ریال می‌خری و شارژ می‌کنی،<br>با احراز هویت و فاکتور رسمی.'},
'm2':{**SA,'t':'عالیه! پس همین الان دامنه‌ی<br>سایت گلخونه‌م رو می‌خرم!'},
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
