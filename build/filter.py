import numpy as np,sys
w=int(sys.argv[1])
a=np.fromfile(sys.argv[2],np.uint8).reshape(-1,w,3).astype(np.float32)
S=a.copy()
weight=np.ones(a.shape[:2],dtype=np.float32)
for i in range(-2,3):
 for j in range(-2,3):
    if i==j==0:continue
    b=np.roll(a,(i,j),axis=(0,1))
    u=np.exp(-np.sum((a-b)**2,axis=2)/560.-(i*i+j*j)/5.)
    S+=u[:,:,None]*b
    weight+=u
sys.stdout.buffer.write(np.rint(S/weight[:,:,None]).astype(np.uint8).tobytes())
