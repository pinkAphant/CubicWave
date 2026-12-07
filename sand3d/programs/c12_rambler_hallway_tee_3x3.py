"""Three-arm rambler hallway with a shelved linen niche."""
import sand3d as s3d
from c12_rambler_common import box

OAK = ("oak", "#be8f58")
BIRCH = ("birch", "#f4f0e8")
LIGHT = ("light", "#fff2d4")
PIECE_META = {"colliderMode": "trimesh", "mass_kg": {"linen_closet_door_hinge": 30.0}}


def build():
    parts = [box("oak_floor", 3000, 3000, 200, OAK),
             box("ceiling_soffit", 3000, 3000, 200, BIRCH, z=2800),
             box("recessed_light", 500, 500, 30, LIGHT, z=2770, emission=1.0),
             box("closet_back", 1800, 100, 2400, BIRCH, y=1450, z=200),
             box("closet_left", 100, 600, 2400, BIRCH, x=-950, y=1200, z=200),
             box("closet_right", 100, 600, 2400, BIRCH, x=950, y=1200, z=200)]
    for z in (850, 1450, 2050):
        parts.append(box("linen_shelf", 1800, 550, 50, BIRCH, y=1200, z=z))
    jamb = box("linen_left_jamb", 100, 100, 2200, BIRCH, x=-850, y=900, z=200)
    parts.extend((jamb, box("linen_right_jamb", 100, 100, 2200, BIRCH, x=850, y=900, z=200),
                  box("linen_header", 1800, 100, 500, BIRCH, y=900, z=2400)))
    door = box("linen_door", 1580, 40, 2080, BIRCH, y=880, z=210)
    knob = box("linen_knob", 45, 40, 45, ("brass", "#d8a84e"), x=680, y=840, z=1150)
    leaf = s3d.group("linen_door", door, knob)
    s3d.joint("linen_closet_door_hinge", leaf, on=s3d.bbox(jamb, "+X-Z"), axis="Z", range=(0, 100))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_hallway_tee_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_hallway_tee_3x3.glb")
