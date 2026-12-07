"""camp_fire_tripod_pot — 1560x1560x1680 mm campfire with lashed timber cooking tripod.

Rock boulders encircle a glowing soil/ember bed with crossed logs; three angled
8-facet bark tripod poles (planted at the d=1560 ring) meet at a rope-lashed
apex (z=1666) suspending a steel chain and S-hook holding a hollow matte-black
cauldron (d=360, z=580..820) with amber stew and a hinged domed lid
(joint pot_lid_hinge, revolute axis -X, range 0..95 deg).
"""
import math
import random

import sand3d as s3d

ROCK = ("rock", "#7A756C")
SOIL = ("soil", "#4A382A")
BARK = ("bark", "#5A4430")
WALNUT = ("walnut", "#5E3A20")
STEEL = ("steel", "#33383D")
ROPE = ("fabric", "#C9B48A")
EMBER = ("light", "#FF7A2A")
STEW = ("light", "#E08A3C")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "tripod_pole_0",
    "mass_kg": {"tripod_pole_0": 40.0},
    "root_extras": {"propRole": "campfire_tripod", "socketType": "fire", "contactDots": []},
}


def build():
    rng = random.Random(7)
    parts = []

    # soil/ember bed (lifted 4 mm so rock bottoms are not coplanar)
    with s3d.facets(12):
        bed = s3d.cylinder("fire_bed", 1260, 60)
    parts.append(s3d.material(s3d.at(bed, z=4), *SOIL))
    with s3d.facets(8):
        ember = s3d.dome("ember_mound", 380, 110)
    parts.append(s3d.material(s3d.at(ember, z=60), *EMBER))

    # ten rock boulders trimmed flush to the d=1560 envelope
    rock_spec = []
    for a in (0, 90, 180, 270):
        rock_spec.append((a, 240, 250))
    for a in (45, 135, 225, 315):
        rock_spec.append((a, 200, 210))
    for a in (22.5, 202.5):
        rock_spec.append((a, 180, 180))
    for i, (adeg, d, h) in enumerate(rock_spec):
        a = math.radians(adeg)
        rc = 780 - d / 2
        if adeg in (0, 90, 180, 270):
            rock = s3d.box(f"ring_rock_{i}", d, d, h)
            rock = s3d.at(rock, x=rc * math.cos(a), y=rc * math.sin(a), z=0)
        else:
            with s3d.facets(6):
                rock = s3d.cylinder(f"ring_rock_{i}", d, h)
            rock = s3d.at(rock, rz=rng.uniform(0, 360),
                          x=rc * math.cos(a), y=rc * math.sin(a), z=0)
        parts.append(s3d.material(rock, *ROCK))

    # crossed burning logs
    for i, (rz, z0) in enumerate(((20, 90), (110, 120), (200, 100), (290, 130))):
        with s3d.facets(6):
            log = s3d.cylinder(f"fire_log_{i}", 80, 460)
        log = s3d.at(log, rx=78, rz=rz, x=0, y=0, z=z0)
        parts.append(s3d.material(log, *WALNUT))

    # three angled bark tripod poles meeting at the lashed apex
    for i, rx in enumerate((24.4, 24.0, 23.6)):
        a = math.radians(i * 120 + 30)
        ln = round(1654 / math.cos(math.radians(rx)))
        rb = round(ln * math.sin(math.radians(rx)))
        with s3d.facets(6):
            pole = s3d.cylinder(f"tripod_pole_{i}", 68, ln)
        pole = s3d.at(pole, rx=rx, rz=math.degrees(a) + 180,
                      x=rb * math.sin(a), y=-rb * math.cos(a), z=12)
        parts.append(s3d.material(pole, *BARK))

    # lashed rope apex
    with s3d.facets(6):
        lash = s3d.torus("apex_lashing", 120, 34)
    parts.append(s3d.material(s3d.at(lash, z=1560), *ROPE))

    # vertical steel chain rod and S-hook down to the pot lid knob
    with s3d.facets(6):
        chain = s3d.cylinder("chain_rod", 16, 700)
    parts.append(s3d.material(s3d.at(chain, z=900), *STEEL))
    with s3d.facets(6):
        hook = s3d.torus("s_hook", 44, 12)
    hook = s3d.at(hook, rx=90, z=900)
    parts.append(s3d.material(hook, *STEEL))

    # hollow matte-black cauldron filled with simmering stew
    with s3d.facets(12):
        pot = s3d.cylinder("cauldron", 360, 240)
        pot_cav = s3d.cylinder("pot_cavity", 320, 220)
    pot = s3d.cut(pot, s3d.at(pot_cav, z=30))
    pot = s3d.at(pot, z=580)
    s3d.material(pot, *STEEL)
    with s3d.facets(8):
        stew = s3d.cylinder("stew_surface", 324, 176)
    parts.append(s3d.material(s3d.at(stew, z=606), *STEW))

    # domed hinged lid with steel knob
    with s3d.facets(8):
        lid = s3d.dome("pot_lid", 380, 70)
    lid = s3d.at(lid, z=818)
    s3d.material(lid, *STEEL)
    with s3d.facets(6):
        knob = s3d.sphere("lid_knob", 36)
    knob = s3d.at(knob, z=880)
    s3d.material(knob, *STEEL)
    lid_group = s3d.group("pot_lid_group", lid, knob)

    s3d.joint("pot_lid_hinge", lid_group, on=s3d.bbox(pot, "+Y+Z"), axis="-X", range=(0, 95))

    return s3d.assembly("camp_fire_tripod_pot", *parts, pot, lid_group)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_fire_tripod_pot.glb")
