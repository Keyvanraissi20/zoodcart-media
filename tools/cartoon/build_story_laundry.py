"""2026-12-14 story "laundry" (F4 myth-vs-fact, آنلاین, laundromat "Bubble Wash"). Usage: build_story_laundry.py <workdir> preview <t1,t2,..> | video
Workdir needs scene.html (copy of scene_story_laundry.html), font/, aud/<key>_f.wav."""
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
K=['n1','k1','z1','k2','z2','n2']
D={k:dur(k) for k in K}
cues={};E={}; G=0.1
t=0.25; cues['n1']=[t,D['n1']]; t+=D['n1']+G
E['m1']=t; cues['k1']=[t,D['k1']]; t=max(t+D['k1'],E['m1']+2.0)+G
E['stamp']=t; cues['z1']=[t,D['z1']]; E['f1']=t+min(1.3,D['z1']*0.3); t=max(t+D['z1'],E['f1']+2.2)+G
E['p']=t; cues['k2']=[t,D['k2']]; E['pay']=t+max(1.2,D['k2']*0.45); t=max(t+D['k2'],E['pay']+0.9)+G
E['s1']=t; cues['z2']=[t,D['z2']]; t=max(t+D['z2'],E['s1']+2.6)+0.15
E['cta']=t; cues['n2']=[t+0.15,D['n2']]
total=cues['n2'][0]+D['n2']+0.7
KV={'who':'کاوه','col':'#1098AD'}; NZ={'who':'نازنین','col':'#C2255C'}
lines={'n1':{'who':'','t':'باور یا واقعیت؟ برای خرید از اپ‌های خارجی،<br>حتماً کارت بانکی خارجی لازمه!'},
'k1':{**KV,'t':'نازنین خانم، می‌خوام نسخه‌ی کامل اپ زبان<br>رو بخرم، ولی کارت خارجی ندارم...'},
'z1':{**NZ,'t':'باور غلطه! ویزا کارت مجازی زودکارت رو<br>با ریال می‌خری و شارژش می‌کنی.'},
'k2':{**KV,'t':'کارت رو توی اپ وارد کردم...<br>پرداخت شد! اشتراکم فعال شد.'},
'z2':{**NZ,'t':'اپ‌استور، هوش مصنوعی، موسیقی و دوره‌ها<br>هم همین‌طوره. فقط از سایت و اپ رسمی<br>پرداخت کن.'},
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
