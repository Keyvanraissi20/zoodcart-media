"""Reel waffle-truck mix (2026-12-27): + festival crowd bed, waffle-iron sizzle, plate slide, truck bell;: declined buzz (dec*), add click, tap click, approval beep, receipt printer, whoosh on panel changes. Mix dialogue clips (aud/<key>_f.wav, placed per timeline.json cues) + simple synthesized SFX onto silent.mp4 -> final.mp4.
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
for ck in ['add','tap','retry']: sfx(CLICK,0.06,E[ck],0.5)
for p in ['wal','pos2','shIn']: sfx("sin(2*PI*(500+700*t)*t)*0.35",0.25,E[p],0.2)
for ek in ['dec1','dec2']: sfx("(sin(2*PI*110*t)+0.6*sin(2*PI*165*t))*0.5*gt(sin(2*PI*14*t),0)",0.45,E[ek],0.45)
if 'ok' in E: sfx("(random(0)-0.5)*0.6*gt(sin(2*PI*30*t),0)",0.9,E['ok']+0.3,0.12)
if 'ok' in E:  # POS approval beep (soft double)
    sfx("sin(2*PI*880*t)*exp(-6*t)",0.18,E['ok'],0.35); sfx("sin(2*PI*1320*t)*exp(-5*t)",0.4,E['ok']+0.13,0.35)
if 'ok' in E: sfx("(random(0)-0.5)*0.5*exp(-3*t)",0.7,E['ok']+0.5,0.15)  # plate slides on the counter
if 'ok' in E: sfx("sin(2*PI*2093*t)*exp(-5*t)+0.5*sin(2*PI*3136*t)*exp(-7*t)",0.8,E['ok']+1.5,0.18)  # truck service bell
sfx("(random(0)-0.5)*0.22*(0.7+0.3*sin(2*PI*0.7*t))*(0.6+0.4*sin(2*PI*3.1*t+sin(2*PI*0.4*t)))",E['cta'],0,0.10)  # soft festival crowd bed
sfx("(random(0)-0.5)*0.5*(0.6+0.4*gt(sin(2*PI*37*t),0.3))",1.6,1.2,0.05); sfx("(random(0)-0.5)*0.5*(0.6+0.4*gt(sin(2*PI*37*t),0.3))",1.6,E['shIn']+1.5,0.05)  # waffle-iron sizzle
if 'cta' in E: sfx("sin(2*PI*(300+900*t)*t)*0.4",0.4,E['cta'],0.25)
f.append(''.join(lab)+f"amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{T:.2f},alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg','-y','-v','error','-i','silent.mp4',*inp,'-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-level','4.1','-c:a','aac','-b:a','160k','-ar','44100','-shortest','-movflags','+faststart','final.mp4'],check=True)
