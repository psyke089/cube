from pathlib import Path
import numpy as np,trimesh,ast
base=Path('Spiegelwuerfel')
source=(base/'Spiegelwuerfel.scad').read_text()
path=ast.literal_eval(source.split('pfad = ')[1].split(';')[0])
a,b=[trimesh.load(base/f'Spiegelwuerfel_Teil_{i}.stl') for i in 'AB']
b.apply_transform(np.array([[1,0,0,0],[0,-1,0,120],[0,0,-1,120],[0,0,0,1]]))
for m in (a,b):
 assert m.is_volume and m.is_watertight and m.euler_number==2
 assert m.is_winding_consistent
 print(m.bounds,m.volume)
def local(v,s):
 x,y,z=v.T
 return np.stack([(x,y,z),(y,120-x,z),(120-x,120-y,z),(120-y,x,z)][s],axis=1)
# Pure outer seam on each face, at every vertex, with staggered inner joint.
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="2070" height="800" viewBox="0 0 2070 800"><rect width="100%" height="100%" fill="#f3f5f4"/>']
def label(x,y,t,size,weight='normal'):
 svg.append(f'<text font-family="DejaVu Sans" x="{x}" y="{y}" fill="#143d42" font-size="{size}" font-weight="{weight}">{t}</text>')
label(50,66,'Spiegelraster  /  Umlaufende Fuge',40,'bold')
label(50,114,'24 × 24 Felder je Fläche   ·   5 mm Raster   ·   A unten in Petrol   ·   B oben in Sand   ·   Außenansichten',25)
n=0
for s,steps in enumerate(path):
    boundary=steps+[[24,0]]
    heights=[h for (i,h),(j,_) in zip(steps,boundary[1:]) for _ in range(j-i)]
    assert len(heights)==24 and heights[-1]==path[(s+1)%4][0][1]
    n+=sum(heights)
    for k,m in enumerate([a,b]):
        v=local(m.vertices,s)
        actual=v[(abs(v[:,1])<1e-4)&(v[:,2]>0)&(v[:,2]<120)][:,[0,2]]
        expected=[[0,heights[0]*5],[120,heights[-1]*5]]
        for (i,h),(j,g) in zip(steps,steps[1:]):
            x=j*5+(.16 if k==0 else -.16)*np.sign(g-h)
            expected.extend([[x,h*5],[x,g*5]])
        assert all(np.min(np.linalg.norm(actual-q,axis=1))<.001 for q in expected)
        assert all(np.min(np.linalg.norm(np.array(expected)-q,axis=1))<.001 for q in actual)
    X,Y=50+s*495,210
    label(X,180,['01   Vorne','02   Rechts','03   Hinten','04   Links'][s],27,'bold')
    svg.append(f'<g transform="translate({X},{Y})"><rect width="480" height="480" fill="#edc693"/>')
    for j,h in enumerate(heights):svg.append(f'<rect x="{j*20}" y="{480-h*20}" width="20" height="{h*20}" fill="#287c81"/>')
    for j in range(25):
        svg.append(f'<path d="M {j*20} 0v480 M 0 {j*20}h480" stroke="white" opacity=".8" stroke-width="{1.8 if j%5==0 else .9}"/>')
    pts=' '.join(f'{j*20},{480-h*20} {(j+1)*20},{480-h*20}' for j,h in enumerate(heights))
    svg.append(f'<polyline points="{pts}" stroke="#0a3338" stroke-width="4" fill="none"/></g>')
    label(X,733,f'A   {sum(heights)} Felder     /     B   {576-sum(heights)} Felder',21)
label(50,781,'Je 576 weitere Felder für Boden und Deckel. An den Stufen die Bewegungsfuge freihalten. Darstellung schematisch.',21)
svg.append('</svg>')
print(n+576,3456-n-576)
Path('build/raster.svg').write_text(''.join(svg))
