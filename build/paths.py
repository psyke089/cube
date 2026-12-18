from pathlib import Path
import math,re,json
from collections import defaultdict
from html import escape
import numpy as np
from itertools import pairwise
lines=defaultdict(list)
coords=re.compile(r'([XYZIJE])(-?\d*\.?\d+)')
for fn in sorted(Path('build').glob('*.txt')):
 name=fn.stem
 data=fn.read_text()
 meta=dict(l.split('=',1) for l in fn.with_suffix('.meta').read_text().splitlines() if '=' in l)
 assert meta['printer_model']=='COREONEL_INDX8T' and meta['fill_density']=='20%' and meta['layer_height']=='0.2'
 assert set(re.findall('^T(\\d+)',data,re.M))=={'0'}
 assert all(x in data for x in ['M862.3 P "COREONEL-INDX"','M862.1 T0 P0.4 A0 F1','M115 U9.0.0','M862.6 P"INDX lock"','M862.6 P"Input shaper"','M73 P100 R0'])
 assert ';TYPE:Support' not in data
 boxes=[]
 for obj in json.loads(meta['objects_info'])['objects']:
    pts=np.array(obj['polygon'])
    boxes.append((*pts.min(0),*pts.max(0)))
 layers=[]; x=y=z=0; width=.45; kind=''; n=0; hits=defaultdict(set)
 limits=[300,275,0,0]
 for l in data[data.index(';LAYER_CHANGE'):].splitlines():
    if l.startswith(';Z:'):layers.append(float(l[3:]));continue
    if l.startswith(';WIDTH:'):width=float(l[7:]);continue
    if l.startswith(';TYPE:'):
        kind=l[6:]
        if kind=='Custom':break
    if not l.startswith(('G1','G2','G3','G0')) or not layers:continue
    p={k:float(v) for k,v in coords.findall(l)}
    a,b=x,y;x=p.get('X',x);y=p.get('Y',y);z=p.get('Z',z)
    if p.get('E',0)<=0 or (a==x and b==y):continue
    assert abs(z-layers[-1])<.001,(l,z,layers[-1])
    match=[i for i,(lft,btm,rgt,top) in enumerate(boxes) if lft<=min(a,x) and max(a,x)<=rgt and btm<=min(b,y) and max(b,y)<=top]
    assert len(match)==1,(name,l,boxes,a,b,x,y)
    hits[match[0]].add(z); n+=1
    limits=[min(limits[0],x,a),min(limits[1],y,b),max(limits[2],x,a),max(limits[3],y,b)]
    if (name.endswith('komplett') and z in (0.2,46,89.4,30.6)) or (name=='Passungstest' and z in (24.4,7.6)):
        points=[(a,b),(x,y)]
        if l[1] in '23':
            cx,cy=a+p.get('I',0),b+p.get('J',0)
            r=math.hypot(a-cx,b-cy)
            start,end=math.atan2(b-cy,a-cx),math.atan2(y-cy,x-cx)
            angle=(end-start)%(2*math.pi)
            if l[1]=='2':angle-=2*math.pi
            points=[(cx+r*math.cos(t),cy+r*math.sin(t)) for t in np.linspace(start,start+angle,13)]
        lines[z].append((points,kind,width))
 assert np.allclose(layers,np.arange(1,len(layers)+1)*.2)
 assert layers[-1]==float(meta['max_layer_z'])
 assert sorted(len(v) for v in hits.values())==([425,460] if len(boxes)==2 else [len(layers)])
 print(name,len(layers),n,'XY',limits,'layers per object',list(map(len,hits.values())))
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1720" height="1220" viewBox="0 0 1720 1220"><rect width="100%" height="100%" fill="#f3f5f4"/>']
def label(x,y,t,size,color='#123f45',weight='normal'):
 svg.append(f'<text font-family="DejaVu Sans" font-size="{size}" fill="{color}" x="{x}" y="{y}" font-weight="{weight}">{escape(t)}</text>')
label(60,73,'Spiegelwürfel  /  Druckbahnen',42,weight='bold')
label(60,119,'CORE One L+ INDX 8T     ·     Tool 1     ·     Prusament PLA     ·     0,20 mm     ·     20 % Grid',24)
colors={'External perimeter':'#0b4147','Perimeter':'#258384','Internal infill':'#e89946','Bridge infill':'#bc5865'}
def panel(x,y,w,h,z,title,box):
 label(x,y,title,24,weight='bold')
 left,bottom,right,top=box
 W,H=right-left,top-bottom
 svg.append(f'<svg x="{x}" y="{y+22}" width="{w}" height="{h}" viewBox="0 0 {W} {H}" overflow="hidden"><rect width="{W}" height="{H}" fill="white"/>')
 for pts,k,width in lines[z]:
    if not any(left-1<=a<=right+1 and bottom-1<=b<=top+1 for a,b in pts):continue
    xy=' '.join(f'{a-left:.3f},{top-b:.3f}' for a,b in pts)
    svg.append(f'<polyline points="{xy}" stroke="{colors.get(k,"#62a5ac")}" fill="none" stroke-width="{width*.91}" stroke-linecap="round"/>')
 svg.append('</svg>')
panel(60,192,780,384,.2,'01   Erste Schicht  ·  0,2 mm',(18,72.5,282,202.5))
panel(880,192,780,384,46,'02   Stufen und Innenraum  ·  46 mm',(18,72.5,282,202.5))
panel(60,678,780,200,89.4,'03   A  /  Rastzunge  ·  89,4 mm',(70,79,101,87))
panel(880,678,780,200,30.6,'04   B  /  Rasttasche  ·  30,6 mm',(204,190,235,198))
panel(60,968,780,190,24.4,'05   Passungstest A  ·  24,4 mm',(128,123,172,134))
panel(880,968,780,190,7.6,'06   Passungstest B  ·  7,6 mm',(128,141,172,152))
svg.append('</svg>')
Path('build/paths.svg').write_text(''.join(svg))
