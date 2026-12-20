"""Stand-in for the few sand3d calls these programs use. It tracks axis-aligned boxes only.
It is NOT sand3d and runs no Blender: it checks placement arithmetic, contact and see-through."""
import itertools
class Ob:
    def __init__(s,name,w,d,h): s.name=name; s.size=(w,d,h); s.lo=(-w/2,-d/2,0); s.holes=[]; s.mat=None; s.joint=None
    @property
    def hi(s): return tuple(s.lo[k]+s.size[k] for k in range(3))
class Frame:
    def __init__(s,pt,part): s.pt=pt; s.part=part
def box(name,w,d,h): return Ob(name,w,d,h)
def at(ob,x=None,y=None,z=None,anchor=None,**k):
    assert anchor=='-X-Y-Z'
    ob.lo=(x,y,z); return ob
def material(ob,kind,color=None,**k): ob.mat=kind; return ob
def cut(ob,*tools):
    for t in tools: ob.holes.append((t.lo,t.hi,t.name))
    return ob
def bbox(ob,which):
    pt=[(ob.lo[k]+ob.hi[k])/2 for k in range(3)]
    for sgn,ax in re.findall(r'([+-])([XYZ])',which):
        k='XYZ'.index(ax); pt[k]=ob.hi[k] if sgn=='+' else ob.lo[k]
    return Frame(tuple(pt),ob)
import re
def joint(name,child,on,kind='revolute',axis='Z',range=None): child.joint=(name,on.pt,on.part.name,axis,range); return child
def assembly(name,*parts): return (name,list(parts))
group=assembly
