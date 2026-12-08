"""Leaping koi-carp parade wagon with twin arched orange koi sculptures."""
import sand3d as s3d

BED = ("painted_metal", "#2A588A")
KOI = ("painted_metal", "#E65C28")
TRIM = ("painted_metal", "#F2EFE6")
WOOD = ("oak", "#6E4728")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    # Wave-sculpted float bed seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("float_bed", 2200, 1050, 260), *BED), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wave_crest_l", 620, 960, 140), *TRIM), x=-720, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("wave_crest_r", 620, 960, 140), *TRIM), x=720, z=260))

    # Twin arched koi sculptures
    with s3d.facets(8):
        for side, sx in [("l", -520), ("r", 520)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"koi_body_{side}", 260, 680), *KOI), x=sx, z=400, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cone(f"koi_tail_{side}", 240, 280, d2=40), *TRIM), x=sx + 420, z=480, ry=90))

    # Banner masts
    for side, sx in [("l", -960), ("r", 960)]:
        parts.append(s3d.at(s3d.material(s3d.cylinder(f"mast_{side}", 56, 1550), *WOOD), x=sx, z=260))
        parts.append(s3d.at(s3d.material(s3d.box(f"banner_{side}", 360, 24, 420), *KOI), x=sx + 180, z=1380))

    return s3d.assembly("wf_lny_koi_banner_wagon", *parts)
