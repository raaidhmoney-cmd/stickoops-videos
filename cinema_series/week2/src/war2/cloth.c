// position-based cloth seen from above (z toward the camera) + z-buffered renderer
#include <math.h>
#include <string.h>
#include <stdlib.h>
typedef struct{int a,b;float l,k;}Con;
static int NX,NY,N,nc; static float *P,*Q; static Con *C; static float bl,br,bt,bb;
void cl_init(int nx,int ny,float sp,float x0,float y0,float L,float R,float T,float B){NX=nx;NY=ny;N=nx*ny;P=realloc(P,N*12);Q=realloc(Q,N*12);C=realloc(C,sizeof(Con)*N*8);nc=0;bl=L;br=R;bt=T;bb=B;
 for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){int k=j*nx+i;P[3*k]=x0+i*sp;P[3*k+1]=y0+j*sp;P[3*k+2]=60;}
 memcpy(Q,P,N*12);
#define AD(i2,j2,kk) if((i2)>=0&&(i2)<nx&&(j2)<ny){int m=(j2)*nx+(i2);float dx=((i2)-i)*sp,dy=((j2)-j)*sp;C[nc].a=k;C[nc].b=m;C[nc].l=sqrtf(dx*dx+dy*dy);C[nc].k=kk;nc++;}
 for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){int k=j*nx+i;AD(i+1,j,1.f)AD(i,j+1,1.f)AD(i+1,j+1,.35f)AD(i-1,j+1,.35f)AD(i+2,j,.10f)AD(i,j+2,.10f)}}
void cl_cut(const int*cut){int m=0;for(int q=0;q<nc;q++){int a=C[q].a,b=C[q].b;int ia=a%NX,ja=a/NX,ib=b%NX,jb=b/NX;int sa=ia>=cut[ja],sb=ib>=cut[jb];if(sa==sb)C[m++]=C[q];}nc=m;}
void cl_get(float*o){memcpy(o,P,N*12);} void cl_set(const float*o){memcpy(P,o,N*12);memcpy(Q,o,N*12);}
// bumps: x,y,rx,ry,h ; pins: idx,x,y,z ; dome: x,y,rx,ry,h
static float hgt(float x,float y,const float*bp,int nb){float h=0;if(x<bl)h=-fminf(150,(bl-x)*4.f);if(x>br)h=-fminf(150,(x-br)*4.f);if(y>bb)h=fminf(h,-fminf(150,(y-bb)*4.f));
 for(int q=0;q<nb;q++){const float*b=bp+5*q;float dx=(x-b[0])/b[2],dy=(y-b[1])/b[3],r=dx*dx+dy*dy;if(r<1){float v=b[4]*sqrtf(1-r);if(v>h)h=v;}}return h;}
void cl_step(float dt,int it,const float*bp,int nb,const int*pi,const float*pp,int np,float mu,float damp,const float*dm,float wx){
 for(int k=0;k<N;k++){float*p=P+3*k,*q=Q+3*k;for(int c=0;c<3;c++){float v=(p[c]-q[c])*damp;q[c]=p[c];p[c]+=v;}p[2]-=5200*dt*dt;p[0]+=wx*dt*dt;
  if(dm[4]>0){float dx=(p[0]-dm[0])/dm[2],dy=(p[1]-dm[1])/dm[3],r=dx*dx+dy*dy;if(r<1){float tz=dm[4]*(1-r)*(1-r*.2f);if(p[2]<tz)p[2]+=(tz-p[2])*.13f;}}}
 for(int s=0;s<it;s++){
  for(int e=0;e<nc;e++){Con*c=C+e;float*a=P+3*c->a,*b=P+3*c->b;float d0=b[0]-a[0],d1=b[1]-a[1],d2=b[2]-a[2];float d=sqrtf(d0*d0+d1*d1+d2*d2)+1e-6f;float g=(d-c->l)/d*.5f*c->k;if(d<c->l&&c->k>.9f)g*=.55f;a[0]+=d0*g;a[1]+=d1*g;a[2]+=d2*g;b[0]-=d0*g;b[1]-=d1*g;b[2]-=d2*g;}
  for(int q=0;q<np;q++){float*p=P+3*pi[q];p[0]=pp[3*q];p[1]=pp[3*q+1];p[2]=pp[3*q+2];}}
 { // layers of the same cloth keep their order and a thickness
  static int hd[70*130],nx_[8000];static float zs[8000],zt[8000];for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){float v=0;int c=0;for(int u=i-3;u<=i+3;u++)if(u>=0&&u<NX){v+=P[3*(j*NX+u)+2];c++;}zt[j*NX+i]=v/c;}for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){float v=0;int c=0;for(int u=j-3;u<=j+3;u++)if(u>=0&&u<NY){v+=zt[u*NX+i];c++;}zs[j*NX+i]=v/c;}const float cs=22;memset(hd,-1,sizeof hd);const float th=15;
  for(int k=0;k<N;k++){float*p=P+3*k;int cx=(int)((p[0]+300)/cs),cy=(int)((p[1]-200)/cs);if(cx<1||cy<1||cx>=69||cy>=129){nx_[k]=-2;continue;}
   for(int yy=cy-1;yy<=cy+1;yy++)for(int xx=cx-1;xx<=cx+1;xx++)for(int m=hd[yy*70+xx];m>=0;m=nx_[m]){int di=abs(m%NX-k%NX),dj=abs(m/NX-k/NX);if(di+dj<7)continue;float*o=P+3*m;float dx=o[0]-p[0],dy=o[1]-p[1];if(dx*dx+dy*dy>21*21)continue;
     float dz=p[2]-o[2],d0=zs[k]-zs[m];if(fabsf(dz)>=th&&dz*d0>0)continue;if(fabsf(dz)>=60)continue;float sg=fabsf(d0)>.5f?(d0>0?1:-1):(k>m?1:-1);float g=(th*sg-dz)*.5f*.5f;p[2]+=g;o[2]-=g;Q[3*k+2]+=g*.9f;Q[3*m+2]-=g*.9f;}
   int c=cy*70+cx;nx_[k]=hd[c];hd[c]=k;}}
 for(int k=0;k<N;k++){float*p=P+3*k,*q=Q+3*k;float h=hgt(p[0],p[1],bp,nb)+5;if(p[2]<h){p[2]=h;p[0]=q[0]+(p[0]-q[0])*(1-mu);p[1]=q[1]+(p[1]-q[1])*(1-mu);if(q[2]<h)q[2]=h;}}}
// ---- render: rgba (h*w*4) and depth at output size, 2x2 supersampled inside
static float ss(float a,float b,float x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
void cl_draw(const float*pos,int nx,int ny,const int*cut,const float*M,int W,int H,unsigned char*out,float*dep,float du,float dv){
 int w=W*2,h=H*2;float*zb=malloc(sizeof(float)*w*h);unsigned char*cb=malloc(w*h*3);for(int i=0;i<w*h;i++)zb[i]=-1e9f;
 int n=nx*ny;float*S=malloc(n*12),*Nn=calloc(n,12),*cv=calloc(n,4);
 for(int j=0;j<ny;j++)for(int i=0;i<nx;i++){int k=j*nx+i;const float*p=pos+3*k;float pz=1+p[2]*.00042f;float X=M[0]*p[0]+M[1]*p[1]+M[2],Y=M[3]*p[0]+M[4]*p[1]+M[5];X=(X-W*.5f)*pz+W*.5f;Y=(Y-H*.5f)*pz+H*.5f;S[3*k]=X*2;S[3*k+1]=Y*2;S[3*k+2]=p[2];
  int i0=i?i-1:i,i1=i<nx-1?i+1:i,j0=j?j-1:j,j1=j<ny-1?j+1:j;if(cut){if((i0>=cut[j])!=(i>=cut[j]))i0=i;if((i1>=cut[j])!=(i>=cut[j]))i1=i;}
  const float*a=pos+3*(j*nx+i0),*b=pos+3*(j*nx+i1),*c=pos+3*(j0*nx+i),*d=pos+3*(j1*nx+i);float u0=b[0]-a[0],u1=b[1]-a[1],u2=b[2]-a[2],v0=d[0]-c[0],v1=d[1]-c[1],v2=d[2]-c[2];float a0=u1*v2-u2*v1,a1=u2*v0-u0*v2,a2=u0*v1-u1*v0;float l=sqrtf(a0*a0+a1*a1+a2*a2)+1e-6f;Nn[3*k]=a0/l;Nn[3*k+1]=a1/l;Nn[3*k+2]=a2/l;cv[k]=p[2]-(a[2]+b[2]+c[2]+d[2])*.25f;}
 for(int j=0;j<ny-1;j++)for(int i=0;i<nx-1;i++){if(cut){int s=(i>=cut[j]);if((i+1>=cut[j])!=s||(i>=cut[j+1])!=s||(i+1>=cut[j+1])!=s)continue;}
  int q[4]={j*nx+i,j*nx+i+1,(j+1)*nx+i,(j+1)*nx+i+1};int T[2][3]={{q[0],q[1],q[2]},{q[1],q[3],q[2]}};
  for(int t=0;t<2;t++){float*A=S+3*T[t][0],*B=S+3*T[t][1],*D=S+3*T[t][2];float ar=(B[0]-A[0])*(D[1]-A[1])-(B[1]-A[1])*(D[0]-A[0]);if(fabsf(ar)<1e-3f)continue;int back=ar<0;
   int x0=floorf(fminf(A[0],fminf(B[0],D[0]))),x1=ceilf(fmaxf(A[0],fmaxf(B[0],D[0]))),y0=floorf(fminf(A[1],fminf(B[1],D[1]))),y1=ceilf(fmaxf(A[1],fmaxf(B[1],D[1])));if(x0<0)x0=0;if(y0<0)y0=0;if(x1>=w)x1=w-1;if(y1>=h)y1=h-1;
   for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float px=x+.5f,py=y+.5f;float b1=((px-A[0])*(D[1]-A[1])-(py-A[1])*(D[0]-A[0]))/ar,b2=((B[0]-A[0])*(py-A[1])-(B[1]-A[1])*(px-A[0]))/ar,b0=1-b1-b2;if(b0<-1e-4f||b1<-1e-4f||b2<-1e-4f)continue;
    float z=b0*A[2]+b1*B[2]+b2*D[2];int o=y*w+x;if(z<=zb[o])continue;zb[o]=z;float n0=0,n1=0,n2=0,c=0,u=0,v=0;float bb_[3]={b0,b1,b2};for(int m=0;m<3;m++){int k=T[t][m];n0+=bb_[m]*Nn[3*k];n1+=bb_[m]*Nn[3*k+1];n2+=bb_[m]*Nn[3*k+2];c+=bb_[m]*cv[k];u+=bb_[m]*(k%nx);v+=bb_[m]*(k/nx);}
    if(back){n0=-n0;n1=-n1;n2=-n2;}float l=sqrtf(n0*n0+n1*n1+n2*n2)+1e-6f;n0/=l;n1/=l;n2/=l;float d=.52f*n0-.50f*n1+.69f*n2;float lit=.46f*ss(-.10f,.42f,d)+.34f*ss(.40f,.72f,d)+.20f*ss(.74f,.97f,d);lit*=1-.42f*ss(0,9,-c);lit+=.10f*ss(2,10,c);
    float r,g,bl_;u*=du;v*=dv;{float fu=u-floorf(u),fv=v-floorf(v);int su=fu<.5f,sv=fv<.5f;float mix_=(su+sv)*.5f;r=246-(246-196)*mix_;g=214-(214-40)*mix_;bl_=172-(172-56)*mix_;float lu=fabsf(fu-.75f),lv=fabsf(fv-.75f);if(lu<.030f||lv<.030f){r=255;g=206;bl_=84;}lu=fabsf(fu-.25f);lv=fabsf(fv-.25f);if(lu<.028f||lv<.028f){r=70;g=24;bl_=66;}
     float wv=.965f+.035f*sinf(u*150)*sinf(v*150);r*=wv;g*=wv;bl_*=wv;}
    if(back){r=r*.86f+26;g=g*.88f+20;bl_=bl_*.9f+22;}float k0=.40f+.68f*lit;float sr=k0*.96f+.02f,sg=k0*.94f+.01f,sb=k0*.92f+.10f*(1-lit);r*=sr;g*=sg;bl_*=sb;cb[3*o]=r>255?255:r;cb[3*o+1]=g>255?255:g;cb[3*o+2]=bl_>255?255:bl_;}}}
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int s0=0,s1=0,s2=0,c=0;float z=-1e9f;for(int a=0;a<2;a++)for(int b=0;b<2;b++){int o=(2*y+a)*w+2*x+b;if(zb[o]>-1e8f){c++;s0+=cb[3*o];s1+=cb[3*o+1];s2+=cb[3*o+2];if(zb[o]>z)z=zb[o];}}int o=y*W+x;if(c){out[4*o]=s0/c;out[4*o+1]=s1/c;out[4*o+2]=s2/c;out[4*o+3]=c*255/4;}else out[4*o]=out[4*o+1]=out[4*o+2]=out[4*o+3]=0;dep[o]=z;}
 free(zb);free(cb);free(S);free(Nn);free(cv);}
