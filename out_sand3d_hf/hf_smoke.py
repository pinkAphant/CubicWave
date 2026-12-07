import sand3d as s3d


def chair():
    a = s3d.at(seat(), y=-65, z=393)
    b = s3d.at(leg_frame(), x=252, y=-30)
    c = s3d.transform(s3d.copy(b), mirror="x")
    d = s3d.at(back_support(), x=208, y=40, z=418)
    e = s3d.transform(s3d.copy(d), mirror="x")
    f = s3d.at(back_panel(), y=225, z=492.4)
    return s3d.assembly("chair", a,b,c,d,e,f)


def seat(w=476, d=442, h=94, t=32, dish=16, r=6):
    sections=[]
    for y,width,top,thick in [(-221,250,21,18),(-202,357,43,t),(-156,466,59,t),(-105,472,71,t),(-61,w,75,t),(34,472,77,t),(152,463,70,t),(203,364,62,t),(221,280,57,24)]:
        p=s3d.poly([(-width/2,top+dish),s3d.spline([(-width/2,top+dish),(0,top),(width/2,top+dish)]),(width/2,top+dish-thick),s3d.spline([(width/2,top+dish-thick),(0,top-thick),(-width/2,top+dish-thick)])],fillet=r)
        sections.append(s3d.at(p,on=s3d.Frame(origin=(0,y,0),normal=(0,-1,0))))
    ob=s3d.loft("seat",*sections)
    s3d.material(ob,"plastic",color="#575b59")
    return s3d.group("seat_group",ob)


def leg_frame(w=30, d=434, h=498, t=16, bend=42, slope=0.207):
    foot=d/2-t/2
    top=h-t/2
    path=s3d.spline([(0,-foot,0),(0,-foot+slope*top/2,top/2),(0,-foot+slope*(top-bend),top-bend),(0,-100,top-t/2),(0,-70,top),(0,70,top),(0,100,top-t/2),(0,foot-slope*(top-bend),top-bend),(0,foot-slope*top/2,top/2),(0,foot,0)])
    ob=s3d.sweep("frame",s3d.rect(w=w,d=t,r=t/3),path=path)
    s3d.material(ob,"chrome",color="#8c9192")
    return s3d.group("leg_frame_group",ob)


def back_support(w=30, d=362, h=226, t=16):
    path=s3d.spline([(0,-d/2,t),(0,-d/2+20,t*2),(0,d/2-65,t),(0,d/2-25,t*2),(0,d/2,h)])
    ob=s3d.sweep("support",s3d.rect(w=w,d=t,r=t/3),path=path)
    s3d.material(ob,"chrome",color="#8c9192")
    return s3d.group("back_support_group",ob)


def back_panel(w=482, d=122, h=317.2, t=38, bow=26, rise=42, lean=0.18, r=10):
    sections=[]
    for x,f in [(-w/2,1),(-w/2+r,0.75),(-w/3,0.25),(0,0),(w/3,0.25),(w/2-r,0.75),(w/2,1)]:
        bottom=rise*f
        top=h-rise*f
        y=-d/2-r+bow*(1-(2*x/w)**2)
        p=s3d.poly([(y+lean*bottom,bottom),(y+lean*top,top),(y+lean*top+t,top),(y+lean*bottom+t,bottom)],fillet=r)
        sections.append(s3d.at(p,z=x))
    ob=s3d.at(s3d.loft("back",*sections),rx=90,rz=90)
    s3d.material(ob,"plastic",color="#575b59")
    return s3d.group("back_panel_group",ob)


PIECE_META = {'colliderMode': 'convexHull', 'root_extras': {'propRole': 'chair', 'socketType': 'floor', 'contactDots': []}, 'dynamic_root': True, 'root_node': 'back'}


def build():
    return chair()
