"""Pop-up mesh butterfly raising enclosure with potted milkweed inside."""
import sand3d as s3d

FABRIC = ("fabric", "#F4F4F0")
TRIM = ("plastic", "#24A848")
POT = ("ceramic", "#B85A3A")
LEAF = ("leaf", "#2E8B4E")
FLOWER = ("leaf", "#E84A5F")


def build():
    parts = []
    # Hollowed fabric net cube (320 x 320 x 320)
    outer = s3d.at(s3d.material(s3d.box("mesh_cube_outer", 320, 320, 320), *FABRIC), z=0)
    inner = s3d.at(s3d.box("mesh_cube_inner", 300, 300, 300), z=10)
    parts.append(s3d.cut(outer, inner))

    # 8 corner trim posts (32 x 32 x 320)
    for px in (-144, 144):
        for py in (-144, 144):
            parts.append(s3d.at(s3d.material(s3d.box(f"trim_post_{px}_{py}", 32, 32, 320), *TRIM), x=px, y=py, z=0))

    # Top vent frame (320 x 320 x 40) at z=320..360
    vent_outer = s3d.at(s3d.material(s3d.box("top_vent_frame", 320, 320, 40), *TRIM), z=320)
    vent_cut = s3d.at(s3d.box("top_vent_cut", 260, 260, 40), z=320)
    parts.append(s3d.cut(vent_outer, vent_cut))

    # Potted milkweed inside (z=10..140)
    with s3d.facets(8):
        pot = s3d.at(s3d.material(s3d.cone("milkweed_pot", 110, 90, d2=140), *POT), z=10)
        parts.append(pot)
    for i, (lx, ly, lz) in enumerate([(-24, 0, 100), (24, 0, 110), (0, -24, 105), (0, 24, 115), (0, 0, 120)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"milkweed_leaf_{i}", 48, 24, 10), *LEAF), x=lx, y=ly, z=lz, rz=i * 72))
    with s3d.facets(6):
        bud = s3d.at(s3d.material(s3d.sphere("milkweed_bud", 36), *FLOWER), z=124)
        parts.append(bud)

    return s3d.assembly("pet_butterfly_habitat_mesh_cube", *parts)
