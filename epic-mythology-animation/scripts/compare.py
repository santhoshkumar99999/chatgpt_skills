"""Create a synchronized split screen, eight comparison pairs and per-frame data."""
from pathlib import Path
import sys,csv,subprocess as sp,json
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from validate_video import check
def read_movie(path,w,h):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(path),'-vf',f'scale={w}:{h}','-pix_fmt','rgb24','-fps_mode','passthrough','-f','rawvideo','-']),dtype='uint8').reshape(-1,h,w,3)
def sound(path):
    a=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),'-f','f32le','-ar','48000','-ac','1','-']),'<f4')
    n=round(len(a)/2000)
    assert max(abs(a))<.999 and np.std(a)>.0001
    return np.sqrt(np.mean(np.square(a[:2000*n].reshape(n,2000)),axis=1)),float(abs(a).max())
def delta(a,b):return round(float(abs(a.astype(np.int16)-b).mean()),4)
def font(n):
    for file in ['C:/Windows/Fonts/georgiab.ttf','DejaVuSans.ttf']:
        try:return ImageFont.truetype(file,n)
        except OSError:pass
    return ImageFont.load_default(size=n)
def compare(old,root):
    new=root/'film_v2.mp4';port=root/'vertical_test.mp4'
    check(new,1920,1080,24,360,'h264');check(port,1080,1920,24,72,'h264')
    qc=root/'review';qc.mkdir(exist_ok=True)
    a=read_movie(old,320,180);b=read_movie(new,320,180)
    assert len(a)==len(b)==360
    env,peak=sound(new);p_env,p_peak=sound(port)
    rows={r['frame']:r for r in json.loads((root/'Landscape/motion.json').read_text())}
    with (qc/'frame_pairs.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['frame','seconds','V1_V2_mean_RGB_difference','V1_temporal_change','V2_temporal_change','V2_RMS','lid','wrist_deg','projected_tip_x','projected_tip_y','reach_error','min_margin'])
        for i in range(360):
            r=rows.get(i,{})
            w.writerow([i,round(i/24,4),delta(a[i],b[i]),delta(a[i],a[max(i-1,0)]),delta(b[i],b[max(i-1,0)]),round(float(env[i]),6),r.get('lid'),r.get('wrist'),*r.get('tip',[None,None]),r.get('arm_error'),r.get('margin')])
    marks=[60,150,180,210,240,270,300,330]
    page=Image.new('RGB',(764,1610),'#211827');d=ImageDraw.Draw(page)
    for x,txt in [(102,'01    Original'),(434,'02    Revised')]:d.text((x,26),txt,'#ffe4ac',font(22))
    for j,i in enumerate(marks):
        y=70+191*j
        d.text((14,y+69),f'{i/24:.2f}s','#ffdc99',font(17));d.text((15,y+97),f'F {i:03d}','#ceb7ac',font(13))
        page.paste(Image.fromarray(a[i]),(102,y));page.paste(Image.fromarray(b[i]),(434,y))
    page.save(qc/'before_after.jpg',quality=95)
    strip=Image.new('RGB',(960,6*180))
    for j,i in enumerate([94,95,96,97,149,150,154,158,164,191,192,193,286,287,288,289,348,359]):
        strip.paste(Image.fromarray(b[i]),(320*(j%3),180*(j//3)))
    strip.save(qc/'cuts.jpg',quality=94)
    for k in range(12):
        sheet=Image.new('RGB',(960,1080))
        for j in range(30):
            i=k*30+j
            im=Image.fromarray(np.concatenate([a[i],b[i]],axis=1)).resize((320,90))
            sheet.paste(im,(320*(j%3),108*(j//3)))
            ImageDraw.Draw(sheet).text((320*(j%3)+3,108*(j//3)+90),str(i),'white',font(12))
        sheet.save(qc/f'frames-{k*30:03d}.jpg',quality=91)
    print('AAC peaks',peak,p_peak,'all paired',len(a))
    sp.run(['ffmpeg','-v','error','-y','-i',str(old),'-i',str(new),'-filter_complex','[0:v]scale=640:360[l];[1:v]scale=640:360[r];[l][r]hstack=inputs=2[v]','-map','[v]','-map','1:a','-c:a','copy','-c:v','libx264','-preset','veryfast','-crf','19','-movflags','+faststart',str(qc/'side_by_side.mp4')],check=True)
if __name__=='__main__':compare(Path(sys.argv[1]),Path(sys.argv[2]))
