"""Story winter-market mix (2026-12-21, F2 tips حضوری; copy of mix_story_mall.py): wallet click, tap clicks + approval double beep x3, pan whooshes, footsteps, summary pops.
Usage: run inside the work dir that holds silent.mp4, timeline.json and aud/."""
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
for ck in ['add','t1','t2','t3']: sfx(CLICK,0.06,E[ck],0.5)
for p in ['h1','p1','p2','p3','sm']: sfx("sin(2*PI*(500+700*t)*t)*0.35",0.25,E[p],0.2)
for p in ['p1','p2','p3']:
    for j in range(3): sfx("sin(2*PI*110*t)*exp(-40*t)",0.12,E[p]-0.1+j*0.24,0.35)  # footsteps during the pan
sfx("sin(2*PI*220*t)*exp(-12*t)",0.25,0.75,0.35)  # no-wallet thud
for ok in ['k1','k2','k3']:
    o=E[ok]; sfx("sin(2*PI*880*t)*exp(-6*t)",0.18,o,0.33); sfx("sin(2*PI*1320*t)*exp(-5*t)",0.4,o+0.13,0.33)
for j in range(3): sfx("sin(2*PI*%d*t)*exp(-14*t)"%(700+j*180),0.15,E['sm']+0.8+j*0.2,0.25)
sfx("sin(2*PI*(300+900*t)*t)*0.4",0.4,E['cta'],0.25)
f.append(''.join(lab)+f"amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{T:.2f},alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg','-y','-v','error','-i','silent.mp4',*inp,'-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-level','4.1','-c:a','aac','-b:a','160k','-ar','44100','-shortest','-movflags','+faststart','final.mp4'],check=True)
