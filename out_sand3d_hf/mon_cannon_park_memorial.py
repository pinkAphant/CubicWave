"""mon_cannon_park_memorial — 1450x2650x1380 mm historic park brass cannon display.

Chamfered concrete display pad, twin stepped walnut gun cheeks bolted with steel
cross-transoms, two 10-facet spoked walnut wheels with steel tires, a tapered
12-facet dark-patina cannon barrel pitched up 12 deg, and a pyramid of cast-steel
cannonballs beside the trail.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#84847d")
WALNUT = ("walnut", "#4f3520")
STEEL = ("steel", "#3f444b")
BRONZE = ("copper", "#6d5a3a")


def _wheel(name, x):
    """Spoked walnut wheel with steel tire, plane YZ, axle along X, resting on the pad."""
    parts = []
    with s3d.facets(8):
        tire = s3d.torus(f"{name}_steel_tire", 910, 90)
        rim = s3d.torus(f"{name}_walnut_rim", 740, 90)
        hub = s3d.cylinder(f"{name}_hub", 170, 130)
    parts.append(s3d.at(tire, x=x, z=640, ry=90))
    parts.append(s3d.at(rim, x=x, z=640, ry=90))
    parts.append(s3d.at(hub, x=x - 65, z=640, ry=90))
    for i in range(5):
        spoke = s3d.box(f"{name}_spoke_{i}", 56, 56, 430)
        parts.append(s3d.at(spoke, x=x - 14 + i * 7, z=640, rx=i * 72))
    return parts


def build():
    pad = s3d.box("display_pad", 1450, 2650, 140)
    pad = s3d.chamfer(pad, 40, edges="side")
    pad = s3d.material(pad, *CONCRETE)

    parts = [pad]

    # twin stepped walnut gun cheeks + steel cross-transoms
    for sx in (-1, 1):
        cheek_lo = s3d.at(s3d.box(f"cheek_lower_{sx}", 120, 1500, 300), x=sx * 250, y=-350, z=140)
        cheek_hi = s3d.at(s3d.box(f"cheek_upper_{sx}", 120, 950, 320), x=sx * 250, y=-550, z=440)
        parts.append(s3d.material(cheek_lo, *WALNUT))
        parts.append(s3d.material(cheek_hi, *WALNUT))
    for ty in (-950, -150):
        tr = s3d.at(s3d.box(f"cross_transom_{ty}", 640, 90, 90), y=ty, z=380)
        parts.append(s3d.material(tr, *STEEL))

    # spoked wheels
    wheel_parts = _wheel("wheel_l", -600) + _wheel("wheel_r", 600)
    for i, wp in enumerate(wheel_parts):
        kind = STEEL if ("tire" in wp.name or "hub" in wp.name) else WALNUT
        parts.append(s3d.material(wp, *kind))

    # tapered 12-facet dark-patina barrel, breech d=340 -> muzzle d=230, l=2100, +12 deg
    with s3d.facets(10):
        barrel = s3d.cone("cannon_barrel", 340, 2100, d2=230)
    with s3d.facets(8):
        breech = s3d.sphere("breech_knob", 190)
    barrel = s3d.hole(barrel, 110, on=(0, 0), depth=520)
    barrel = s3d.at(barrel, x=0, y=-850, z=836, rx=-78)
    breech = s3d.at(breech, x=0, y=-880, z=812)
    parts.append(s3d.material(barrel, *BRONZE))
    parts.append(s3d.material(breech, *BRONZE))

    # trunnion pins tying the barrel breech to both cheeks
    with s3d.facets(6):
        trunnion = s3d.at(s3d.cylinder("barrel_trunnion", 80, 560), x=-280, y=-780, z=720, ry=90)
    parts.append(s3d.material(trunnion, *STEEL))

    # cast-steel cannonball pyramid beside the trail
    balls = [(-460, -700), (-286, -700), (-373, -548)]
    for i, (bx, by) in enumerate(balls):
        with s3d.facets(8):
            b = s3d.sphere(f"cannonball_{i}", 180)
        parts.append(s3d.material(s3d.at(b, x=bx, y=by, z=230), *STEEL))
    with s3d.facets(8):
        top_ball = s3d.sphere("cannonball_top", 180)
    parts.append(s3d.material(s3d.at(top_ball, x=-373, y=-649, z=375), *STEEL))

    return s3d.assembly("mon_cannon_park_memorial", *parts)
