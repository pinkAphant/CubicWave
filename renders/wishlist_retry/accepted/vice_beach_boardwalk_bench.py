"""Vice City C12 beach_pastel boardwalk bench with curved armrests and trash bin."""
import sand3d as s3d

BLUE = ("painted_metal", "#8EC5E8")
BEIGE = ("painted_metal", "#E0CBB0")
DARK = ("steel", "#2B2D42")
BIN = ("painted_metal", "#4A5768")


def build():
    parts = []
    # Two cast-metal bench legs seated at z=0
    for side, lx in [("left", -280), ("right", 280)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{side}", 48, 520, 420), *DARK), x=lx, z=0))

    # Sandy beige slatted seat (650 x 520 x 40 at z=420..460)
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat", 650, 520, 40), *BEIGE), z=420))

    # Powder blue slatted backrest (z=460..860)
    parts.append(s3d.at(s3d.material(s3d.box("bench_backrest", 650, 44, 400), *BLUE), y=238, z=460))

    # Curved armrests on both sides (top at z=650)
    with s3d.facets(8):
        for side, sx in [("left", -305), ("right", 305)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"armrest_post_{side}", 36, 36, 190), *BLUE), x=sx, y=-180, z=460))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"armrest_curl_{side}", 40, 460), *BLUE), x=sx, y=220, z=630, rx=90))

    # Attached cylindrical trash bin on right side (x=425 -> total width 650)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("trash_bin", 240, 620), *BIN), x=425, y=40, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trash_bin_lid", 250, 30), *BEIGE), x=425, y=40, z=620))

    return s3d.assembly("vice_beach_boardwalk_bench", *parts)
