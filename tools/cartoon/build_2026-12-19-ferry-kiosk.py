"""2026-12-19 REEL "ferry-kiosk" (حضوری, ferry ticket kiosk at a harbor on a trip). Usage: build_2026-12-19-ferry-kiosk.py <workdir> preview <t1,..> | video
Workdir needs scene.html (copy of scene_2026-12-19-ferry-kiosk.html), font/, aud/<key>_f.wav."""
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
K=['hook','d1','c1','s1','d2','s2','d3','cta']
D={k:dur(k) for k in K}
cues={};E={}
t=0.25; cues['hook']=[t,D['hook']]; E['dec1']=t+D['hook']*0.8; t+=D['hook']+0.1
E['d1s']=t; cues['d1']=[t,D['d1']]; E['retry']=t+0.2; E['dec2']=t+min(1.3,D['d1']*0.45); t+=D['d1']+0.1
E['c1s']=t; cues['c1']=[t,D['c1']]; t+=D['c1']
E['shIn']=t-0.2; t=E['shIn']+0.45
E['s1s']=t; cues['s1']=[t,D['s1']]; E['wal']=t+D['s1']*0.45; t+=D['s1']+0.1
E['d2s']=t; cues['d2']=[t,D['d2']]; t+=D['d2']+0.1
E['s2s']=t; cues['s2']=[t,D['s2']]; E['add']=t+0.25; E['pos2']=max(E['add']+1.2,t+D['s2']*0.55); E['tap']=max(t+D['s2'],E['pos2']+1.0); E['ok']=E['tap']+0.8
t=E['ok']+0.25
E['d3s']=t; cues['d3']=[t,D['d3']]; t+=D['d3']+0.5
E['cta']=t; cues['cta']=[t+0.3,D['cta']]
total=cues['cta'][0]+D['cta']+1.1
YS={'who':'کیمیا','col':'#C2255C'}; PR={'who':'سینا','col':'#0C8599'}; KS={'who':'فروشنده‌ی بلیت','col':'#1C3D7A'}
lines={'hook':{'who':'','t':'بندرِ یه شهر خارجی، کشتیِ جزیره داره راه می‌افته...<br>و کارت کیمیا رد می‌شه!'},
'd1':{**YS,'t':'وای نه! کارتم رد شد؟<br>کشتی ده دقیقه‌ی دیگه حرکت می‌کنه!'},
'c1':{**KS,'t':'ببخشید خانم، این کارت قبول نشد.'},
's1':{**PR,'t':'نگران نباش! ویزا کارت زودکارتت<br>رو به ولت گوشیت اضافه کن.'},
'd2':{**YS,'t':'همین الان؟<br>با گوشی پول بلیت رو بدم؟'},
's2':{**PR,'t':'آره، اضافه شد!<br>حالا گوشی رو بگیر نزدیک کارتخوان.'},
'd3':{**YS,'t':'پرداخت شد!<br>بدو بریم، کشتی منتظره!'}}
cfg={'cues':cues,'ev':E,'lines':lines}
AM={k:amps(k) for k in D}
json.dump({'cfg':cfg,'total':total},open(S+'/timeline.json','w'),ensure_ascii=False,indent=1)
html=open(S+'/scene.html').read().replace('<script>',f'<script>window.CUES={json.dumps(cfg,ensure_ascii=False)};window.AMPS={json.dumps(AM)};</script><script>',1)
open(S+'/scene_built.html','w').write(html)
print('total',round(total,2),{k:round(v,2) for k,v in E.items()})
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+S+'/scene_built.html'); pg.wait_for_timeout(500)
    pg.evaluate("document.fonts.ready")
    pg.on('console',lambda m:print('JS',m.text))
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
