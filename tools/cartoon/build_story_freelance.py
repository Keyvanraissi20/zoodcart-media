"""2027-01-01 story "freelance" (F5 montage, آنلاین: web hosting / online conference ticket / streaming subscription). Usage: build_story_freelance.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_freelance.html), font/, aud/<key>_f.wav."""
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
E['s1']=t; cues['b1']=[t,D['b1']]; E['bt']=t+max(1.9,D['b1']*0.62); E['bk']=E['bt']+0.6; E['tk']=E['bk']+0.3; t=max(t+D['b1'],E['tk']+1.5)+0.1
E['s2']=t; cues['b2']=[t,D['b2']]; E['bt2']=t+max(1.2,D['b2']*0.55); E['bk2']=E['bt2']+0.6; E['tk2']=E['bk2']+0.3; t=max(t+D['b2'],E['bk2']+0.3)+0.1
E['v1']=t; cues['v1']=[t,D['v1']]; t=max(t+D['v1'],E['tk2']+1.4)+0.2
E['s3']=t; cues['b3']=[t,D['b3']]; E['bt3']=t+max(1.2,D['b3']*0.5); E['bk3']=E['bt3']+0.6; E['np']=E['bk3']+0.4; t=max(t+D['b3'],E['np']+1.0)+0.3
E['p4']=t; cues['n2']=[t+0.2,D['n2']]; E['cta']=t+0.2+D['n2']*0.5
total=cues['n2'][0]+D['n2']+1.1
HS={'who':'هستی','col':'#E67700'}; AR={'who':'آرمان','col':'#2B8A3E'}
lines={'n1':{'who':'','t':'یه روز با هستی، طراح فریلنسر؛<br>سه پرداخت خارجی، فقط با گوشی!'},
'b1':{**HS,'t':'صبح، هاست سایت نمونه‌کارم رو<br>با ویزا کارت زودکارت خریدم.'},
'b2':{**HS,'t':'ظهر، بلیط کنفرانس آنلاین<br>طراحی رو هم گرفتم!'},
'v1':{**AR,'t':'منم دارمش! با ریال شارژش می‌کنم،<br>فاکتور رسمی هم داره.'},
'b3':{**HS,'t':'شب، اشتراک فیلم گرفتم<br>که با مامان فیلم ببینیم!'},
'n2':{'who':'','t':'ویزا کارت زودکارت؛<br>پرداخت آنلاین، حضوری و توی سفر.'}}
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
