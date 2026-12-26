"""Compare audio against the clean mix and verify every frame timestamp."""
import json,subprocess as sp,numpy as np,wave
from pathlib import Path
root=Path(__file__).resolve().parent
def audio(path):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),'-vn','-ar','48000','-ac','1','-f','f32le','-']),'<f4')
out={}
for folder,video,n in [('Landscape','film_v2.mp4',360),('Lamp','vertical_test.mp4',72)]:
    v=root/video
    media=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','frame=best_effort_timestamp_time','-of','json',str(v)]))
    pts=[float(f['best_effort_timestamp_time']) for f in media['frames']]
    err=max(abs(t-i/24) for i,t in enumerate(pts));assert len(pts)==n and err<.00001
    clean=audio(root/folder/'mix.wav');aac=audio(v)[:len(clean)]
    assert len(aac)==len(clean)
    corr=float(np.corrcoef(aac,clean)[0,1])
    assert corr>.94,corr
    info={'frames':len(pts),'max_video_time_error_seconds':err,'audio_correlation_at_zero_lag':corr,'peak_dBFS':float(20*np.log10(abs(aac).max()))}
    out[video]=info
    print(video,info)
(root/'sync.json').write_text(json.dumps(out,indent=2))
