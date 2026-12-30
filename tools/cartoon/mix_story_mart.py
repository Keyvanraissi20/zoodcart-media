"""Story mart mix (2026-12-30, F2 حضوری, convenience store; built on atelier): tap click + approval double beep per payment, scanner beeps on the self-checkout, vending drop thunk: typing ticks + click + double beep per online purchase, gift whoosh, chain ticks, fireplace crackle bed.: typing ticks + click + beep on online booking, PAID thud, wallet click, approval beeps on k2/k3, scene whooshes: dialogue clips + SFX (clicks on pay/tap2/tap3, approval beeps, scene whooshes) -> final.mp4. Run inside the work dir.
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
CLICK="sin(2*PI*2200*t)*exp(-60*t)"
for n in [1,2,3]:
    p,b,k=E[f'p{n}'],E[f'b{n}'],E[f'k{n}']
    if n==3:
        for j in range(3): sfx("sin(2*PI*1800*t)",0.08,p+.45+j*.45,0.22)  # scanner beeps
    sfx(CLICK,0.06,b,0.45); sfx("sin(2*PI*880*t)*exp(-6*t)",0.18,k,0.35); sfx("sin(2*PI*1320*t)*exp(-5*t)",0.4,k+0.13,0.35)
    if n==2: sfx("sin(2*PI*(160-80*t)*t)*exp(-10*t)",0.3,k+0.75,0.6)  # juice box drop thunk
for p in ['h1','p1','p2','p3','inf']: sfx("sin(2*PI*(500+700*t)*t)*0.35",0.25,E[p],0.2)
for c in ['c1','c2','c3']: sfx("sin(2*PI*1200*t)*exp(-25*t)",0.12,E[c],0.3)
sfx("sin(2*PI*(300+900*t)*t)*0.4",0.4,E['cta'],0.25)
# soft store tone bed: quiet hiss + faint fridge hum
sfx("(random(0)-0.5)*0.06",T,0,0.25); sfx("sin(2*PI*100*t)*0.05",T,0,0.3)
f.append(''.join(lab)+f"amix=inputs={len(lab)}:normalize=0,apad,atrim=0:{T:.2f},alimiter=limit=0.95[a]")
subprocess.run(['ffmpeg','-y','-v','error','-i','silent.mp4',*inp,'-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-profile:v','high','-level','4.1','-c:a','aac','-b:a','160k','-ar','44100','-shortest','-movflags','+faststart','final.mp4'],check=True)
