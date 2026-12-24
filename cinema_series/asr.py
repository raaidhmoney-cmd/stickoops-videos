from faster_whisper import WhisperModel
import subprocess,numpy as np,sys
m=WhisperModel('small.en',device='cpu',compute_type='int8')
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s=list(m.transcribe(a)[0]); print(f,"".join(q.text for q in s))
