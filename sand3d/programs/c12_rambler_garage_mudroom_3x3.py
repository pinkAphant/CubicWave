"""Open garage-to-kitchen mudroom with a glazed backyard service door."""
import sand3d as s3d
from c12_rambler_common import box, framed_leaf

CERAMIC = ("ceramic", "#6c7278")
OAK = ("oak", "#b28450")
PAINT = ("painted_metal", "#384858")
GLASS = ("glass", "#a4d5f0")
BIRCH = ("birch", "#f2efe8")
PIECE_META = {"colliderMode": "trimesh", "mass_kg": {"mudroom_yard_door_hinge": 38.0}}


def build():
    parts = [box("tiled_floor", 3000, 3000, 200, CERAMIC),
             box("rear_wall", 3000, 200, 2800, BIRCH, y=1400, z=200),
             box("boot_bench_seat", 1800, 500, 100, OAK, y=1050, z=650),
             box("boot_bench_base", 1700, 400, 450, OAK, y=1100, z=200),
             box("upper_cubby_shelf", 2000, 450, 80, OAK, y=1125, z=1900),
             box("cubby_back", 2000, 40, 600, OAK, y=1280, z=1400)]
    for x in (-500, 0, 500):
        parts.append(box("cubby_divider", 50, 450, 600, OAK, x=x, y=1125, z=1400))
    left = box("front_left_pier", 1040, 200, 2800, BIRCH, x=-980, y=-1400, z=200)
    right = box("front_right_pier", 1040, 200, 2800, BIRCH, x=980, y=-1400, z=200)
    lintel = box("front_lintel", 920, 200, 700, BIRCH, y=-1400, z=2300)
    parts.extend((left, right, lintel))
    door = framed_leaf("yard_door", 900, 2080, PAINT, GLASS, y=-1400, z=210)
    pull = box("yard_door_pull", 35, 40, 180, ("brass", "#d8a84e"), x=340, y=-1450, z=1100)
    leaf = s3d.group("yard_door", door, pull)
    s3d.joint("mudroom_yard_door_hinge", leaf, on=s3d.bbox(left, "+X-Z"), axis="Z", range=(0, 100))
    parts.append(leaf)
    return s3d.assembly("c12_rambler_garage_mudroom_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_garage_mudroom_3x3.glb")
