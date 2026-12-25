# Mascot v2 layers, cut from Z-Youtubian-logo.png (2000x2000).
# python3 build-layers.py <Z-Youtubian-logo.png> <out folder>   -> face mouth glasses hair cap neck .png (needs opencv-python-headless, scipy)
import cv2,numpy as np,sys,os
from scipy import ndimage as nd
SRC,OUT=sys.argv[1],sys.argv[2];os.makedirs(OUT,exist_ok=True)
im=cv2.imread(SRC,-1);A=im[...,3];op=A>8
_i=im.astype(int);lab,_=nd.label((A>128)&~((A>128)&(np.maximum(_i[...,2],_i[...,1])<62)))
R=im[...,2].astype(float);G=im[...,1].astype(float)
yy,xx=np.mgrid[0:2000,0:2000]
L=lambda *k:np.isin(lab,k)
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
dil=lambda m,r:cv2.dilate(m.astype(np.uint8),el(r))>0
clo=lambda m,r:cv2.morphologyEx(np.pad(m.astype(np.uint8),60),cv2.MORPH_CLOSE,el(r))[60:-60,60:-60]>0
fh=nd.binary_fill_holes
face=fh(L(423,760,761)|(L(423,760,761)))
face=fh(clo(L(423,760,761),16)&(yy<1500)|L(423))
cap=fh(clo(L(6),14))|L(1,2)
neck=fh(clo(L(844,845,852,855,853,854),14)&(yy>1440))
solid=(lab>0)
hair=solid&~face&~cap&(yy<1115)&~neck
hair=clo(hair,9)&~face&~cap
def save(n,m,rgb=None):
    o=im.copy() if rgb is None else rgb
    a=cv2.GaussianBlur((m*255).astype(np.uint8),(0,0),.8)
    o[...,3]=np.minimum(o[...,3],a);cv2.imwrite(f'{OUT}/{n}.png',cv2.resize(o,(1200,1200),interpolation=cv2.INTER_AREA))
capm=dil(cap,23)&op&~hair&~face;save('cap',capm)
hm=dil(hair,28)&op&~cap&~face&(yy>460)
o=im.copy();cc=capm&(cv2.erode(capm.astype(np.uint8),el(14))>0)&(yy>560);o[cc&~hair]=(40,41,74,255);save('hair',hm|cc,o)
nm=dil(neck,23)&op&~face;save('neck',nm)
# clean face block (rounded pause-button shape, original side lines)
sh=np.zeros((2000,2000),np.uint8)
def rr(x0,y0,x1,y1,r):
    m=np.zeros((2000,2000),np.uint8);cv2.rectangle(m,(x0+r,y0),(x1-r,y1),1,-1);cv2.rectangle(m,(x0,y0+r),(x1,y1-r),1,-1)
    for c in((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)):cv2.circle(m,c,r,1,-1)
    return m
fr=[np.where(face[y])[0] for y in(900,1000,1200,1400,1480)]
sh=rr(461,630,1538,1300,215)|(face&(yy>800)&(yy<1300)).astype(np.uint8)
u=np.clip((yy-1100)/440.,0,1);half=539*(1-u**4)**.25
sh[(yy>=1100)]=0;sh|=((yy>=1100)&(yy<1540)&(abs(xx-999.5)<half)).astype(np.uint8)
sh=(cv2.GaussianBlur(sh.astype(np.float32),(0,0),9)>.5)
out=cv2.GaussianBlur((dil(sh,20)*255).astype(np.uint8),(0,0),1);inn=cv2.GaussianBlur((sh*255).astype(np.uint8),(0,0),1)/255.
t=np.clip((np.arange(2000)-700)/500.,0,1);t=t*t*(3-2*t);c=np.array([13,4,244.])*(1-t[:,None])+np.array([15,13,225.])*t[:,None]
f=np.zeros((2000,2000,4));ink=np.array([12,17,33]);
f[...,:3]=c[:,None,:]*inn[...,None]+ink*(1-inn[...,None]);f[...,3]=out
cv2.imwrite(OUT+'/face.png',cv2.resize(f.astype(np.uint8),(1200,1200),interpolation=cv2.INTER_AREA))
# glasses
gi=face&(lab==0)&(yy>800)&(yy<1300);l2,n=nd.label(gi);s=nd.sum(gi,l2,range(1,n+1));gm=dil(l2==1+int(np.argmax(s)),4)
al=np.clip((215-R)/170,0,1)*gm;g=np.zeros((2000,2000,4));g[...,:3]=ink;g[...,3]=al*255
for cx in(628,1372):
    e=np.zeros((2000,2000),np.uint8);cv2.ellipse(e,(cx,972),(15,24),35 if cx<1000 else -35,0,360,255,-1,cv2.LINE_AA)
    g[e>0]=(156,156,250,0);g[...,3]=np.maximum(g[...,3],e)
cv2.imwrite(OUT+'/glasses.png',cv2.resize(g.astype(np.uint8),(1200,1200),interpolation=cv2.INTER_AREA))
mb=(xx>760)&(xx<1240)&(yy>1245)&(yy<1420);w=np.full((2000,2000,4),255.);w[...,3]=np.clip((G-50)/180,0,1)*mb*255
cv2.imwrite(OUT+'/mouth.png',cv2.resize(w.astype(np.uint8),(1200,1200),interpolation=cv2.INTER_AREA))
