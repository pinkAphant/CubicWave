"""camp_grill_kettle_charcoal — 640x680x980 mm spherical kettle charcoal grill.

Three splayed tubular aluminium legs (rear pair with rubber wheels) joined by a
triangular brushed_steel ash pan, hollow 12-facet glossy black lower kettle
bowl (z=520..770) with glowing charcoal and a recessed chrome grate, and a
domed hinged lid with pine handle and aluminium vent disc (joint lid_hinge,
revolute axis -X, range 0..105 deg).
"""
import math

import sand3d as s3d

ALU = ("aluminium", "#B9C0C7")
RUBBER = ("rubber", "#26282B")
BRUSHED = ("brushed_steel", "#AEB6BD")
BLACK = ("painted_metal", "#23262A")
CHROME = ("chrome", "#D9DEE3")
PINE = ("pine", "#D9B77C")
EMBER = ("light", "#FF7A2A")
CHAR = ("walnut", "#2E2018")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "kettle_bowl",
    "mass_kg": {"kettle_bowl": 18.0},
    "root_extras": {"propRole": "kettle_grill", "socketType": "grill", "contactDots": []},
}


def build():
    parts = []

    # three splayed legs: rear pair (wheeled, wide) and front leg on a foot
    leg_pos = (("rear_west", -260, 280, True), ("rear_east", 260, 280, True), ("front", 0, -320, False))
    for tag, xc, yc, wheeled in leg_pos:
        r = math.hypot(xc, yc)
        ux, uy = xc / r, yc / r
        tilt = math.degrees(math.atan2(r - 230, 640))
        theta = math.degrees(math.atan2(-ux, uy))
        ln = math.hypot(640, r - 230)
        with s3d.facets(8):
            leg = s3d.cylinder(f"leg_{tag}", 25, round(ln))
        leg = s3d.at(leg, rx=tilt, rz=theta, x=xc, y=yc, z=round(12.5 * math.sin(math.radians(tilt))) + 1)
        parts.append(s3d.material(leg, *ALU))
        if wheeled:
            with s3d.facets(12):
                wheel = s3d.cylinder(f"wheel_{tag}", 120, 52)
            wheel = s3d.at(wheel, rx=90, x=xc, y=340, z=60)
            parts.append(s3d.material(wheel, *RUBBER))
        else:
            with s3d.facets(10):
                foot = s3d.cylinder("front_foot", 50, 24)
            parts.append(s3d.material(s3d.at(foot, x=0, y=-315, z=0), *RUBBER))

    # triangular brushed_steel ash-catcher pan hung between the legs
    with s3d.facets(12):
        pan = s3d.cone("ash_pan", 120, 100, d2=580)
    parts.append(s3d.material(s3d.at(pan, z=380), *BRUSHED))

    # leg collar ring tying the three leg tops to the bowl shell
    with s3d.facets(10):
        collar = s3d.torus("leg_collar", 440, 40)
    parts.append(s3d.material(s3d.at(collar, z=620), *ALU))

    # hollow lower kettle bowl (sphere with top cut away, inner cavity)
    with s3d.facets(10):
        bowl = s3d.sphere("kettle_bowl", 580)
        bowl_cav = s3d.sphere("bowl_cavity", 544)
    bowl = s3d.cut(bowl, s3d.at(bowl_cav, z=18))
    bowl = s3d.cut(bowl, s3d.at(s3d.box("bowl_topcut", 700, 700, 400), z=250))
    bowl = s3d.at(bowl, x=0, y=0, z=520)
    s3d.material(bowl, *BLACK)

    # glowing charcoal briquettes and recessed chrome cooking grate
    for i, (cx, cy) in enumerate(((-80, -50), (30, 60), (90, -60))):
        with s3d.facets(5):
            coal = s3d.sphere(f"charcoal_{i}", 64)
        parts.append(s3d.material(s3d.at(coal, x=cx, y=cy, z=526), *(EMBER if i % 2 == 0 else CHAR)))
    with s3d.facets(12):
        grate = s3d.cylinder("cooking_grate", 532, 10)
    parts.append(s3d.material(s3d.at(grate, z=735), *CHROME))

    # domed hinged lid (spherical cap) with pine handle and aluminium vent
    with s3d.facets(10):
        lid = s3d.sphere("kettle_lid", 640)
    lid = s3d.cut(lid, s3d.at(s3d.box("lid_cut", 700, 700, 466), z=-10))
    lid = s3d.at(lid, x=0, y=0, z=302)
    s3d.material(lid, *BLACK)
    handle = s3d.box("lid_handle", 140, 34, 64)
    handle = s3d.at(handle, x=0, y=-40, z=916)
    s3d.material(handle, *PINE)
    with s3d.facets(8):
        vent = s3d.cylinder("vent_disc", 90, 16)
    vent = s3d.at(vent, x=90, y=80, z=912)
    s3d.material(vent, *ALU)
    lid_group = s3d.group("lid_group", lid, handle, vent)

    s3d.joint("lid_hinge", lid_group, on=s3d.bbox(bowl, "+Y+Z"), axis="-X", range=(0, 105))

    return s3d.assembly("camp_grill_kettle_charcoal", *parts, bowl, lid_group)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_grill_kettle_charcoal.glb")
