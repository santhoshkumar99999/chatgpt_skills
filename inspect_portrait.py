"""Review full-height sky continuity and the actual encoded sword path."""
from pathlib import Path
import subprocess as sp,numpy as np,json
from PIL import Image
root=Path(__file__).resolve().parent
motion=json.loads((root/'Lamp/motion.json').read_text())
movie=root/'vertical_test.mp4'
proc=sp.Popen(['ffmpeg','-v','error','-i',str(movie),'-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
strip=Image.new('RGB',(9*108,8*192))
edges=[];tips=[]
for i,r in enumerate(motion):
    rgb=np.frombuffer(proc.stdout.read(1080*1920*3),'u1').reshape(1920,1080,3)
    row=rgb[24:150,:,:3].astype(float)
    edges.append(abs(row[:,47:52].mean()-row[:,52:57].mean()))
    x,y=[int(z*k) for z,k in zip(r['tip'],[1080,1920])]
    local=rgb[y-24:y+48,x-30:x+30].astype(float)
    tips.append(float(local[:,:,0].max()-local[:,:,0].min()))
    strip.paste(Image.fromarray(rgb).resize((108,192)),((i%9)*108,(i//9)*192))
assert proc.wait()==0
print('edge delta max',round(max(edges),2),'tip red-channel range min',min(tips))
assert len(edges)==72 and max(edges)<9
strip.save(root/'review/portrait-72.jpg',quality=94)
(root/'review/portrait_stats.json').write_text(json.dumps({'mean_boundary_deltas':edges,'near_tip_contrast':tips},indent=2))
