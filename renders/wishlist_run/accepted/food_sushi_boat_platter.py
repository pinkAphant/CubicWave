"""Wooden sushi boat platter loaded with nigiri, maki rolls, and wasabi (480x190x130 mm)."""
import sand3d as s3d

OAK = ("oak", "#B5733A")
RICE = ("snow", "#F6F6F2")
NORI = ("leaf", "#1E2E20")
SALMON = ("plastic", "#FF7B54")
TUNA = ("plastic", "#B82E3B")
WASABI = ("leaf", "#6BA840")
GINGER = ("plastic", "#F2B8C8")


def build():
    parts = []
    # Hollowed oak boat hull seated at z=0
    hull_outer = s3d.at(s3d.material(s3d.box("boat_hull", 480, 190, 56), *OAK), z=0)
    hull_cut = s3d.at(s3d.box("boat_cut", 440, 150, 44), z=16)
    parts.append(s3d.cut(hull_outer, hull_cut))

    # 6 maki rolls wrapped in nori with rice tops
    with s3d.facets(8):
        for i in range(6):
            mx = -170 + i * 42
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"maki_{i}", 34, 42), *NORI), x=mx, y=-20, z=16))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"maki_rice_{i}", 24, 10), *RICE), x=mx, y=-20, z=58))

    # Salmon and tuna nigiri mounds
    for i, mat in enumerate([SALMON, SALMON, TUNA, SALMON, TUNA]):
        nx = -120 + i * 60
        parts.append(s3d.at(s3d.material(s3d.box(f"nigiri_rice_{i}", 44, 24, 18), *RICE), x=nx, y=34, z=16))
        parts.append(s3d.at(s3d.material(s3d.box(f"nigiri_top_{i}", 46, 26, 14), *mat), x=nx, y=34, z=34))

    # Wasabi mound and pickled ginger
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("wasabi_mound", 26), *WASABI), x=170, y=34, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("ginger_pile", 34, 24, 16), *GINGER), x=-190, y=34, z=16))

    return s3d.assembly("food_sushi_boat_platter", *parts)
