"""2026-12-23 greenhouse story: same SFX set as the 2026-12-05 quiz mix. Story quiz mix (2026-12-05): tile flip whooshes, pick pop, correct-answer ticks x3, page whooshes, typing ticks, register click + approval beep, PAID thud: dialogue clips + SFX (clicks on pay/tap2/tap3, approval beeps, scene whooshes) -> final.mp4. Run inside the work dir.
Usage: run inside the work dir that holds silent.mp4, timeline.json and aud/. Adjust SFX event keys to the scenario."""
import json,subprocess
tl=json.load(open('timeline.json')); c=tl['cfg']['cues']; E=tl['cfg']['ev']; T=tl['total']
inp=[];f=[];lab=[]; i=1
for k,(s,d) in c.items():
    inp+=['-i',f'aud/{k}_f.wav']; f.append(f"[{i}:a]aformat=sample_rates=44100:channel_layouts=mono,adelay={int(s*1000)}[s{i}]"); lab.append(f"[s{i}]"); i+=1
def sfx(expr,dur,at,vol):
    global i
    inp.extend(['-f','lavfi','-t',str(dur),'-i',f"aevalsrc='{expr}':s=44100"])
    f.append(f"[{i}:a]volume={vol},afade=t=out:st={dur*0.6:.3f}:d={dur*0.4:.3f},aformat=channel_layouts=mono,adelay={int(at*1000)}[s{i}]"); lab.append(f"[s{i}]"); i+=1
CLICK="sin(2*PI*2200*t)*exp(-60*t)"; ERR="(sin(2*PI*160*t)+0.5*sin(2*PI*240*t))*0.5"
WH="sin(2*PI*(500+700*t)*t)*0.35"; TICK="sin(2*PI*1500*t)*exp(-30*t)"
for p in ['o1','o2','o3']: sfx(WH,0.22,E[p],0.25)
sfx("sin(2*PI*660*t)*exp(-12*t)",0.25,E['pick']+0.4,0.35)
for p in ['c1','c2','c3']: sfx("sin(2*PI*1046*t)*exp(-10*t)",0.25,E[p],0.35)
sfx("sin(2*PI*1568*t)*exp(-6*t)",0.5,E['c3']+0.22,0.3)
for p in ['how','p']: sfx(WH,0.25,E[p],0.2)
for p in ['h1','h2','h3']: sfx(TICK,0.1,E[p],0.3)
n=0; x=E['p']+0.5
while x<E['tp']-0.5: sfx(TICK,0.04,x,0.18); x+=0.09
sfx("sin(2*PI*2200*t)*exp(-60*t)",0.06,E['tp'],0.5)
sfx("sin(2*PI*880*t)*exp(-6*t)",0.18,E['k'],0.35); sfx("sin(2*PI*1320*t)*exp(-5*t)",0.4,E['k']+0.13,0.35)
sfx("(sin(2*PI*90*t)+0.6*sin(2*PI*140*t))*exp(-14*t)",0.3,E['pass']+0.85,0.6)
sfx("sin(2*PI*(300+900*t)*t)*0.4",0.4,E['cta'],0.25)
f.append(''.join(lab)+f"amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{T:.2f},alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg','-y','-v','error','-i','silent.mp4',*inp,'-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-level','4.1','-c:a','aac','-b:a','160k','-ar','44100','-shortest','-movflags','+faststart','final.mp4'],check=True)
