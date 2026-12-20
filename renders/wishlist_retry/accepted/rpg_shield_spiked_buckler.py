"""Spiked Iron Buckler 440x160x440 mm seated at z=0.

Circular oak core, heavy steel bolted face plate, and a conical center ramming
spike along +Y (s3d.facets(10)).
"""
import sand3d as s3d

OAK = ("oak", "#6b482c")
STEEL = ("steel", "#424850")
SPIKE = ("steel", "#9aa4ae")


def build():
    with s3d.facets(12):
        core = s3d.at(s3d.material(s3d.cylinder("buckler_core", 440, 40), *OAK),
                      y=20, z=220, rx=90)
        plate = s3d.at(s3d.material(s3d.cylinder("face_plate", 400, 16), *STEEL),
                       y=4, z=220, rx=90)
        spike = s3d.at(s3d.material(s3d.cone("ramming_spike", 90, 140, d2=0), *SPIKE),
                       y=12, z=220, rx=-90)
    bolts = []
    for i in range(8):
        import math
        a = math.radians(i * 45)
        bx = round(150 * math.cos(a))
        bz = 220 + round(150 * math.sin(a))
        with s3d.facets(6):
            bolt = s3d.at(s3d.material(s3d.cylinder(f"plate_bolt_{i}", 26, 26), *STEEL),
                          x=bx, y=-12, z=bz, rx=90)
        bolts.append(bolt)
    return s3d.assembly("rpg_shield_spiked_buckler", core, plate, spike, *bolts)
