import cv2,numpy as np,sys
for f,o in zip(sys.argv[1::2],sys.argv[2::2]):
    c=cv2.VideoCapture(f); n=int(c.get(7)); L=[]; k=0
    while 1:
        ok,im=c.read()
        if not ok: break
        if k%14==0: L.append(cv2.resize(im,(166,295),interpolation=cv2.INTER_AREA))
        k+=1
    L+=[np.zeros_like(L[0])]*(-len(L)%14); cv2.imwrite(o,np.vstack([np.hstack(L[i:i+14]) for i in range(0,len(L),14)]),[1,86]); print(f,n)
