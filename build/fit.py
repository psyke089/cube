exec(open('build/raster.py').read().split("svg=")[0])
def depth(mesh,side,x,z,minimum):
 tri=local(mesh.triangles.reshape((-1,3)),side).reshape((-1,3,3))
 # Interpolate wall sections at the given station along the perimeter.
 f=np.full_like(z,100 if minimum else -100)
 for t in tri:
    hits=[]
    for p,q in zip(t,np.roll(t,1,axis=0)):
        if min(p[0],q[0])<x<max(p[0],q[0]):
            hits.append(p+(q-p)*(x-p[0])/(q[0]-p[0]))
    if len(hits)!=2:continue
    u,v=sorted(hits,key=lambda p:p[2])
    if u[2]==v[2] or min(u[1],v[1])>11:continue
    mask=(z>=u[2])&(z<v[2])
    f[mask]=(np.minimum if minimum else np.maximum)(f[mask],np.interp(z[mask],[u[2],v[2]],[u[1],v[1]]))
 return f
for s,(x,h) in enumerate([(62.5,80),(57.5,45),(62.5,50),(52.5,75)]):
 # last plateau face 3 x=40..65
 z=np.arange(0.005,12,0.01)+h
 ca=depth(a,s,x+.027,z,True)
 cb=depth(b,s,x+.027,z,False)
 assert np.all(ca<11) and np.all(cb>0)
 g=np.array([np.min(ca[i:]-cb[:len(cb)-i]) for i in range(len(ca))])
 print('Seite',s+1,'geschlossen',round(g[0],4),'mm','Federweg',round(-g.min(),4),'mm')
 assert g[0]>.24 and abs(g.min()+.25)<.001
print('Freie Fläche außer Rastprofilen: nur senkrechte bzw. nach oben weisende Flächen')
for mesh in (a,trimesh.load('build/B.stl')):
 indices=(mesh.face_normals[:,2]<-.00001)&(mesh.triangles[:,:,2].max(1)>.0001)
 assert indices.sum()==8
 print('Rampenwinkel gegen die Vertikale',np.rad2deg(np.arcsin(-mesh.face_normals[indices,2])).max())
