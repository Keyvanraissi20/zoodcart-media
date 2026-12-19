"""Reel ferry-kiosk mix (2026-12-19): + ferry horn + sea/gull ambience;: declined buzz (dec*), add click, tap click, approval beep, receipt printer, whoosh on panel changes. Mix dialogue clips (aud/<key>_f.wav, placed per timeline.json cues) + simple synthesized SFX onto silent.mp4 -> final.mp4.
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
if 'ok' in E: sfx("(sin(2*PI*138*t)+0.6*sin(2*PI*207*t)+0.3*sin(2*PI*276*t))*0.4*min(1,t*6)",1.3,E['ok']+1.4,0.35)  # ferry horn
sfx("(random(0)-0.5)*0.25*(0.6+0.4*sin(2*PI*0.18*t))",E['cta'],0,0.12)  # soft sea wash bed
for gt_ in [1.2,E['shIn']+1]: sfx("sin(2*PI*(1800-900*mod(t,0.22))*t)*0.3*gt(0.16,mod(t,0.22))",0.6,gt_,0.12)  # gull calls
if 'cta' in E: sfx("sin(2*PI*(300+900*t)*t)*0.4",0.4,E['cta'],0.25)
f.append(''.join(lab)+f"amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{T:.2f},alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg','-y','-v','error','-i','silent.mp4',*inp,'-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-level','4.1','-c:a','aac','-b:a','160k','-ar','44100','-shortest','-movflags','+faststart','final.mp4'],check=True)
