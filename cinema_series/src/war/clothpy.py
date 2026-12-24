import ctypes as ct,numpy as np,cv2,math
_l=ct.CDLL('/home/claude/toonml/war/libcl.so'); f32=np.ctypeslib.ndpointer(np.float32,flags='C'); i32=np.ctypeslib.ndpointer(np.int32,flags='C'); u8=np.ctypeslib.ndpointer(np.uint8,flags='C')
_l.cl_init.argtypes=[ct.c_int]*2+[ct.c_float]*7; _l.cl_cut.argtypes=[i32]; _l.cl_get.argtypes=[f32]; _l.cl_set.argtypes=[f32]
_l.cl_step.argtypes=[ct.c_float,ct.c_int,f32,ct.c_int,i32,f32,ct.c_int,ct.c_float,ct.c_float,f32,ct.c_float]
_l.cl_draw.argtypes=[f32,ct.c_int,ct.c_int,ct.c_void_p,f32,ct.c_int,ct.c_int,u8,f32,ct.c_float,ct.c_float]
NX,NY,SP=50,43,21.0
def init(x0,y0): _l.cl_init(NX,NY,SP,x0,y0,40,1040,150,1980)
def get(): o=np.zeros((NY*NX,3),np.float32); _l.cl_get(o); return o
def draw(pos,M,cut=None,W=1080,H=1920):
    out=np.zeros((H,W,4),np.uint8); dep=np.zeros((H,W),np.float32); cp=cut.ctypes.data_as(ct.c_void_p) if cut is not None else None
    _l.cl_draw(np.ascontiguousarray(pos,np.float32),NX,NY,cp,np.float32(M),W,H,out,dep,1/8.,1/8.); a=out[...,3]; z=float(math.hypot(M[0],M[3]))
    # ink: outline of the cloth and every fold where one layer hangs over another
    d=np.where(dep<-1e8,-400,dep); g=np.maximum(cv2.dilate(d,np.ones((3,3)))-d,0); e=((g>15*1.0)&(a>0)).astype(np.uint8)*255; k=max(3,int(5*z))|1; e=cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))
    m=(a>40).astype(np.uint8)*255; k2=max(3,int(11*z))|1; o=cv2.subtract(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k2,k2))),m); ink=cv2.GaussianBlur(np.maximum(e,o),(0,0),.9)
    f=out.astype(np.float32); t=ink[...,None]/255.; f[...,:3]=f[...,:3]*(1-t)+np.float32([10,5,12])*t; al=np.maximum(a,ink); f[...,3]=al; f[...,:3]*=al[...,None]/255.
    return f.clip(0,255).astype(np.uint8),m
