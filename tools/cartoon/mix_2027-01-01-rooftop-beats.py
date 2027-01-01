"""Reel rooftop-beats mix (2027-01-01, copy of kitchen-exam) + message ping (msg) + quiet rooftop evening bed + short lofi beat after the download until the CTA.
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
for ck in ['pay','retry']: sfx(CLICK,0.06,E[ck],0.5)
for p in ['zc','co']: sfx("sin(2*PI*(500+700*t)*t)*0.35",0.25,E[p],0.2)
for ek in ['f1','f2']: sfx("(sin(2*PI*110*t)+0.6*sin(2*PI*165*t))*0.5*gt(sin(2*PI*14*t),0)",0.45,E[ek],0.45)
if 'ok' in E:  # POS approval beep (soft double)
    sfx("sin(2*PI*880*t)*exp(-6*t)",0.18,E['ok'],0.35); sfx("sin(2*PI*1320*t)*exp(-5*t)",0.4,E['ok']+0.13,0.35)
for kk in ['k1','k2','k3']: sfx("sin(2*PI*1500*t)*exp(-30*t)",0.12,E[kk],0.3)
sfx("sin(2*PI*1180*t)*exp(-9*t)",0.25,E['msg'],0.35); sfx("sin(2*PI*1570*t)*exp(-8*t)",0.35,E['msg']+0.14,0.35)
# quiet room-tone bed (soft hiss + faint low hum) until the CTA
inp.extend(['-f','lavfi','-t',f"{E['cta']:.2f}",'-i',"aevalsrc='0.12*(random(0)-0.5)+0.04*sin(2*PI*220*t)*(0.5+0.5*sin(2*PI*0.3*t))':s=44100"])
f.append(f"[{i}:a]lowpass=f=700,volume=0.3,afade=t=in:d=0.4,afade=t=out:st={E['cta']-0.6:.2f}:d=0.6,aformat=channel_layouts=mono[s{i}]"); lab.append(f"[s{i}]"); i+=1
# short soft lofi beat from the speaker after the download (kick + hat), until the CTA
bt=E['dlEnd']
while bt<E['cta']-0.3:
    sfx("sin(2*PI*(60+80*exp(-30*t))*t)*exp(-9*t)",0.3,bt,0.35); sfx("(random(0)-0.5)*exp(-60*t)",0.08,bt+0.33,0.12); bt+=0.66
if 'cta' in E: sfx("sin(2*PI*(300+900*t)*t)*0.4",0.4,E['cta'],0.25)
f.append(''.join(lab)+f"amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{T:.2f},alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg','-y','-v','error','-i','silent.mp4',*inp,'-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-level','4.1','-c:a','aac','-b:a','160k','-ar','44100','-shortest','-movflags','+faststart','final.mp4'],check=True)
