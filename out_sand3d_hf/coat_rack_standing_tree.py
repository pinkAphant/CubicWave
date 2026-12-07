"""coat_rack_standing_tree — 480x480x1780 mm freestanding turned oak coat tree,
four splayed base legs, 10-facet post, brass umbrella hoop, two 4-peg tiers."""
import math
import sand3d as s3d

OAK = ("oak", "#8F623B")
BRASS = ("brass", "#C89B3B")
DELTA = 42.0  # leg splay from vertical, deg


def build():
    parts = []
    with s3d.facets(8):
        for i in range(4):
            phi = math.radians(i * 90)
            leg = s3d.at(s3d.cone(f"splayed_leg_{i}", 28, 300, d2=18),
                         x=math.cos(phi) * 230, y=math.sin(phi) * 230, z=9,
                         rx=DELTA, rz=90 + math.degrees(phi) + 180)
            parts.append(s3d.material(leg, *OAK))
    with s3d.facets(10):
        post = s3d.at(s3d.cylinder("turned_post", 58, 1620), z=160)
    parts.append(s3d.material(post, *OAK))
    with s3d.facets(6):
        hoop = s3d.at(s3d.torus("umbrella_hoop", 260, 18), z=560)
    parts.append(s3d.material(hoop, *BRASS))
    for j, (ax, ay) in enumerate(((75, 0), (-75, 0), (0, 75), (0, -75))):
        if ax != 0:
            arm = s3d.at(s3d.box(f"hoop_arm_{j}", 92, 12, 12), x=ax, y=0,
                         z=563)
        else:
            arm = s3d.at(s3d.box(f"hoop_arm_{j}", 12, 92, 12), x=0, y=ay,
                         z=563)
        parts.append(s3d.material(arm, *BRASS))
    for tier, zc in enumerate((1460, 1680)):
        for i in range(4):
            phi = math.radians(i * 90 + tier * 45)
            with s3d.facets(6):
                peg = s3d.at(s3d.cylinder(f"peg_{tier}_{i}", 22, 100),
                             x=math.cos(phi) * 24, y=math.sin(phi) * 24, z=zc,
                             rx=35, rz=90 + math.degrees(phi))
            parts.append(s3d.material(peg, *OAK))
            with s3d.facets(4):
                cap = s3d.at(s3d.sphere(f"peg_cap_{tier}_{i}", 30),
                             x=math.cos(phi) * 66, y=math.sin(phi) * 66,
                             z=zc + 36)
            parts.append(s3d.material(cap, *BRASS))
    return s3d.assembly("coat_rack_standing_tree", *parts)
