import os
import sys, importlib.util, itertools
sys.path.insert(0,'os.path.dirname(os.path.abspath(__file__))'); import s3d_boxmock
sys.modules['sand3d']=s3d_boxmock
def load(p):
    spec=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def inside(lo,hi,plo,phi):  # box plo..phi inside lo..hi
    return all(lo[k]<=plo[k] and phi[k]<=hi[k] for k in range(3))
def overlap(a,b):
    lo=tuple(max(a.lo[k],b.lo[k]) for k in range(3)); hi=tuple(min(a.hi[k],b.hi[k]) for k in range(3))
    return lo,hi
def solid(o,p):
    return all(o.lo[k]<p[k]<o.hi[k] for k in range(3)) and not any(all(h[0][k]<p[k]<h[1][k] for k in range(3)) for h in o.holes)
def seated(host,b):
    # does a face of b touch solid material of host? sample a grid on each face, 0.5 mm outside
    for k in range(3):
        for side in (0,1):
            c=(b.lo[k]-0.5) if side==0 else (b.hi[k]+0.5)
            i,j=[a for a in range(3) if a!=k]
            for fi in range(1,20):
                for fj in range(1,20):
                    p=[0,0,0]; p[k]=c
                    p[i]=b.lo[i]+(b.hi[i]-b.lo[i])*fi/20.0; p[j]=b.lo[j]+(b.hi[j]-b.lo[j])*fj/20.0
                    if solid(host,p): return True
    return False
def run(p, spec_extents, axis_open=None, pts=None):
    m=load(p); name,parts=m.build(); print('==',name)
    los=[min(o.lo[k] for o in parts) for k in range(3)]; his=[max(o.hi[k] for o in parts) for k in range(3)]
    ext=sorted(his[k]-los[k] for k in range(3)); print(' extents',ext,'spec',spec_extents,'OK' if ext==spec_extents else 'MISMATCH'); print(' min z',los[2])
    print(' thinnest primitive',min(min(o.size) for o in parts))
    bad=0; edges=[]
    for a,b in itertools.combinations(parts,2):
        lo,hi=overlap(a,b); d=[hi[k]-lo[k] for k in range(3)]
        if all(x>0 for x in d):
            if not any(inside(h[0],h[1],lo,hi) for o in (a,b) for h in o.holes):
                print('  INTERPENETRATE',a.name,b.name,lo,hi); bad+=1
            elif seated(a,b) or seated(b,a): edges.append((a.name,b.name))
        elif all(x>=0 for x in d) and sorted(d)[1]>0:   # face contact
            edges.append((a.name,b.name))
    # connectivity
    seen={parts[0].name}; ch=True
    while ch:
        ch=False
        for a,b in edges:
            if (a in seen)!=(b in seen): seen|={a,b}; ch=True
    print(' interpenetrations',bad,'| connected', len(seen)==len(parts), [o.name for o in parts if o.name not in seen])
    for o in parts:
        if o.joint: print(' joint',o.joint)
    if pts:
        k=axis_open
        for (u,v) in pts:
            hits=[]
            for o in parts:
                if o.mat in ('glass','chrome'): continue
                if globals().get('OPEN') and o.joint: continue
                lo,hi=o.lo,o.hi
                if not (lo[0]<u<hi[0] and lo[2]<v<hi[2]): continue
                holed=any(h[0][0]<u<h[1][0] and h[0][2]<v<h[1][2] and h[0][1]<=lo[1] and h[1][1]>=hi[1] for h in o.holes)
                if not holed: hits.append(o.name)
            print(f'  ray x={u} z={v}:', 'CLEAR' if not hits else hits)
B=os.path.dirname(os.path.abspath(__file__))+"/"
run(B+'door_interior_36x80_in_wall.py',[150,1830,2438],1,[(0,1000),(-440,30),(440,2040),(-600,1000),(0,2080)])
print(' (open pose: leaf swung 90 deg out of the opening, rays again without it)')
OPEN=True
run(B+'door_interior_36x80_in_wall.py',[150,1830,2438],1,[(0,1000),(-440,30),(440,2040),(-420,1000)])
run(B+'window_fixed_3050_vinyl.py',[68,902,1511],1,[(451,755),(40,40),(862,1471),(20,20)])
run(B+'mirror_wall_poplar_21x36.py',[33,533,914],1,[(266,457),(78,78),(60,60)])
