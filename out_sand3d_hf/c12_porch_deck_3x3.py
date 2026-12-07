"""C12 3000x3000x750 mm raised American rambler front porch deck seated at z=0.

Four corner `concrete` (#8f8f8a) pier footings, heavy `pine` (#9d7649) rim joists,
crisscrossed `birch` (#e8e4da) under-porch lattice skirting on the exterior edges,
and 15 parallel `pine` (#b88c5a) deck planks finishing flush at z=750 mm.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 750
RIM_T, RIM_H = 140, 510
DECK_T = 40

CONCRETE = ("concrete", "#8f8f8a")
RIM = ("pine", "#9d7649")
BIRCH = ("birch", "#e8e4da")
DECK = ("pine", "#b88c5a")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "rim_front",
    "mass_kg": {"rim_front": 300.0},
    "root_extras": {"propRole": "porch_deck", "socketType": "tile", "contactDots": []},
}


def lattice_edge(tag, along_x, sign):
    """Recessed crisscross lattice outside one rim face (front -Y or side +-X)."""
    parts = []
    off = sign * 1450
    for zc, nm in ((210, "rail_bot"), (640, "rail_top")):
        rail = s3d.box(f"lattice_{tag}_{nm}", 2760 if along_x else 100,
                       100 if along_x else 2400, 60)
        rail = s3d.at(rail, x=0 if along_x else off, y=off if along_x else 0, z=zc)
        parts.append(s3d.material(rail, *BIRCH))
    n_slats, c0, pitch = (5, -1160, 580) if along_x else (4, -900, 600)
    for k in range(n_slats):
        c = c0 + pitch * k
        for sgn in (1, -1):
            slat = s3d.box(f"lattice_{tag}_slat_{k}_{'a' if sgn > 0 else 'b'}",
                           30 if along_x else 20, 20 if along_x else 30, 620)
            if along_x:
                slat = s3d.at(slat, x=c - 219 * sgn, y=off + 12 * sgn, z=236, ry=45 * sgn)
            else:
                slat = s3d.at(slat, x=off + 12 * sgn, y=c + 219 * sgn, z=236, rx=45 * sgn)
            parts.append(s3d.material(slat, *BIRCH))
    return parts


def build():
    parts = []

    # corner pier footings
    for i, (px, py) in enumerate(((-1300, -1300), (1300, -1300),
                                  (1300, 1300), (-1300, 1300))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"pier_{i}", 300, 300, 200), x=px, y=py, z=0), *CONCRETE))

    # heavy rim joists, z = 200..710
    parts.append(s3d.material(
        s3d.at(s3d.box("rim_front", W, RIM_T, RIM_H), y=-1330, z=200), *RIM))
    parts.append(s3d.material(
        s3d.at(s3d.box("rim_back", W, RIM_T, RIM_H), y=1430, z=200), *RIM))
    for sx in (-1, 1):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rim_side_{'w' if sx < 0 else 'e'}", RIM_T, 2520, RIM_H),
                   x=sx * 1330, y=0, z=200), *RIM))

    # crisscrossed lattice skirting on the three exterior edges
    parts += lattice_edge("front", along_x=True, sign=-1)
    parts += lattice_edge("west", along_x=False, sign=-1)
    parts += lattice_edge("east", along_x=False, sign=1)

    # 15 parallel deck planks, tops flush at z=750
    for k in range(15):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"deck_plank_{k}", W, 186, DECK_T), y=-1400 + 200 * k, z=710), *DECK))

    return s3d.assembly("c12_porch_deck_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_porch_deck_3x3.glb")
