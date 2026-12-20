"""2026-12-20 story (F1 dialogue, آنلاین, piano lesson in a music room, foreign piano-app subscription). Usage: build_story_piano.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_piano.html), font/, aud/<key>_f.wav (n1,f1,d1,f2,d2,n2)."""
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
K=['n1','f1','d1','f2','d2','n2']
D={k:dur(k) for k in K}
cues={};E={}
t=0.25; cues['n1']=[t,D['n1']]; t=t+D['n1']+0.1
E['f1']=t; cues['f1']=[t,D['f1']]; E['x']=t+max(1.5,D['f1']*0.6); E['btn']=E['x']-0.6; t=max(t+D['f1'],E['x']+1.3)+0.15
E['d1']=t; cues['d1']=[t,D['d1']]; E['r1']=t+0.7+D['d1']*0.2; E['r2']=t+0.7+D['d1']*0.5; E['r3']=E['r2']+0.5; t=max(t+D['d1'],E['r3']+0.9)+0.15
E['f2']=t; cues['f2']=[t,D['f2']]; E['k']=t+1.75; E['tp']=E['k']-0.5; t=max(t+D['f2'],E['k']+1.8)+0.15
E['d2']=t; cues['d2']=[t,D['d2']]; t=max(t+D['d2'],E['d2']+2.8)+0.2
E['cta']=t; cues['n2']=[t+0.2,D['n2']]
total=cues['n2'][0]+D['n2']+0.8
FH={'who':'آیدین','col':'#E8590C'}; DN={'who':'خانم پروانه','col':'#7048E8'}
lines={'n1':{'who':'','t':'آیدین می‌خواد پیانو رو جدی تمرین کنه،<br>ولی یه گره کوچیک داره!'},
'f1':{**FH,'t':'اپ تمرین پیانوی خارجی رو می‌خوام،<br>ولی سایتش کارت بانکیم رو قبول نمی‌کنه!'},
'd1':{**DN,'t':'منم اشتراکمو با ویزا کارت زودکارت می‌دم!<br>از zoodcart.ir بخرش و با ریال شارژش کن.'},
'f2':{**FH,'t':'مشخصات کارت رو زدم... پرداخت شد!<br>اشتراکم فعال شد!'},
'd2':{**DN,'t':'تازه می‌تونی به اپل‌پی یا گوگل‌پی اضافه‌ش کنی<br>و توی سفر با گوشی پرداخت کنی.'}}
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
