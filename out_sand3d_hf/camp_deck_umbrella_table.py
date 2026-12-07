"""camp_deck_umbrella_table — 2400x2400x2480 mm patio table with octagonal umbrella.

Weighted octagonal concrete base (d=520, z=0..120), four splayed steel legs
carrying a round 12-facet slatted birch tabletop (d=1260, z=710..750) on cross
battens, brushed aluminium pole through the table center to z=2480, and an
8-facet cream/terracotta canopy (d=2400, z=1980..2440) on 8 angled steel ribs.
"""
import math

import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
STEEL = ("steel", "#4A4F55")
BIRCH = ("birch", "#C8A97E")
ALU = ("aluminium", "#B9C0C7")
CREAM = ("fabric", "#EFE3C8")
TERRA = ("fabric", "#C96F4A")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "umbrella_base",
    "mass_kg": {"umbrella_base": 60.0},
    "root_extras": {"propRole": "patio_table", "socketType": "table", "contactDots": []},
}


def build():
    parts = []

    # weighted octagonal concrete base
    with s3d.facets(8):
        base = s3d.cylinder("umbrella_base", 520, 120)
    parts.append(s3d.material(s3d.at(base, z=0), *CONCRETE))

    # central aluminium pole through the table
    with s3d.facets(12):
        pole = s3d.cylinder("umbrella_pole", 60, 2360)
    parts.append(s3d.material(s3d.at(pole, z=120), *ALU))

    # four splayed table legs: feet on the ground at r=450, tops under the top
    for i, (dx, dy) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
        phi = math.atan2(dy, dx)
        theta = math.degrees(math.atan2(-math.cos(phi), math.sin(phi)))
        with s3d.facets(8):
            leg = s3d.cylinder(f"table_leg_{i}", 50, 738)
        leg = s3d.at(leg, rx=18, rz=theta,
                     x=450 * math.cos(phi), y=450 * math.sin(phi), z=8)
        parts.append(s3d.material(leg, *STEEL))

    # round 12-facet slatted birch tabletop: plank gaps carved through
    with s3d.facets(12):
        top_disc = s3d.cylinder("tabletop", 1260, 40)
    top_disc = s3d.at(top_disc, z=710)
    cutters = []
    for k, gy in enumerate((-480, -320, -160, 0, 160, 320, 480)):
        cutters.append(s3d.at(s3d.box(f"gap_{k}", 1400, 10, 60), y=gy, z=700))
    top_disc = s3d.cut(top_disc, *cutters)
    parts.append(s3d.material(top_disc, *BIRCH))

    # cross battens under the planks tying every slat together
    for k, (yc, ln) in enumerate(((290, 1000), (-290, 1000), (520, 600), (-520, 600))):
        batten = s3d.box(f"top_batten_{k}", ln, 100, 20)
        parts.append(s3d.material(s3d.at(batten, x=0, y=yc, z=692), *BIRCH))

    # 8 angled steel spreader ribs under the canopy, rooted at the pole
    for i in range(8):
        theta = math.radians(i * 45 + 22.5)
        with s3d.facets(8):
            rib = s3d.cylinder(f"canopy_rib_{i}", 18, 1180)
        rib = s3d.at(rib, rx=91, rz=math.degrees(theta), x=0, y=0, z=1990)
        parts.append(s3d.material(rib, *STEEL))

    # 8-facet canopy: cream shell with a terracotta underside liner
    with s3d.facets(8):
        canopy = s3d.cone("canopy", 2400, 460, d2=120)
        liner = s3d.cone("canopy_liner", 2360, 440, d2=110)
    parts.append(s3d.material(s3d.at(canopy, z=1980), *CREAM))
    parts.append(s3d.material(s3d.at(liner, z=1970), *TERRA))

    # terracotta finial
    with s3d.facets(8):
        finial = s3d.sphere("finial", 90)
    parts.append(s3d.material(s3d.at(finial, z=2390), *TERRA))

    return s3d.assembly("camp_deck_umbrella_table", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_deck_umbrella_table.glb")
