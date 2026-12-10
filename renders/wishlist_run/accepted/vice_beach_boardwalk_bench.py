"""Vice City C12 beach_pastel boardwalk bench with curved armrests and trash bin."""
import sand3d as s3d

BLUE = ("painted_metal", "#8EC5E8")
BEIGE = ("painted_metal", "#E0CBB0")
DARK = ("steel", "#2B2D42")
BIN = ("painted_metal", "#4A5768")


def build():
    parts = []
    # Twin cast-iron boardwalk bench legs at z=0
    for side, lx in [("left", -280), ("right", 280)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{side}", 48, 620, 420), *DARK), x=lx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"back_strut_{side}", 40, 40, 480), *DARK), x=lx, y=260, z=420))

    # Sandy beige slatted seat (650 x 520 x 40 at z=420)
    for sy in (-180, -60, 60, 180):
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_slat_{sy}", 650, 90, 40), *BEIGE), y=sy, z=420))

    # Powder blue slatted backrest (z=520..820)
    for bz in (540, 660, 780):
        parts.append(s3d.at(s3d.material(s3d.box(f"back_slat_{bz}", 650, 36, 80), *BLUE), y=270, z=bz))

    # Curved armrests (top at z=620)
    with s3d.facets(8):
        for side, lx in [("left", -305), ("right", 305)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"arm_post_{side}", 32, 32, 180), *DARK), x=lx, y=-180, z=440))
            parts.append(s3d.at(s3d.material(s3d.box(f"armrest_{side}", 40, 420, 32), *BLUE), x=lx, y=20, z=600))

    # Attached side trash bin (650 x 850 x 820)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("trash_bin", 220, 620), *BIN), x=212, y=-315, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trash_lid", 230, 36), *BLUE), x=212, y=-315, z=620))

    return s3d.assembly("vice_beach_boardwalk_bench", *parts)
