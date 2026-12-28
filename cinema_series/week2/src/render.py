import sys,importlib,cv2
sys.path.insert(0,'/home/claude/toonml'); cv2.setNumThreads(1)
mod,a,b,out,boost=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]=='1'
if boost: import boost
f=importlib.import_module(mod)
if mod=='partfilm': f.KT.CAPY.append((20.0,20.6,.385))
if a<0:
    ims=[cv2.resize(f.KT.frame(int(x)/30)[:,:,::-1],(270,480),interpolation=cv2.INTER_AREA) for x in out.split(':')[1].split(',')]
    import numpy as np; cv2.imwrite(out.split(':')[0],np.hstack(ims))
else: f.KT.run(a,b,out)
