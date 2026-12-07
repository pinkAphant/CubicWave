"""King oak bookcase-headboard bed with bare mattress and drop-front cubby doors."""
import sand3d as s3d

OAK = ("oak", "#A37648")
MATTRESS = ("fabric", "#ECE8E0")
BRASS = ("brass", "#D4A446")

# Platform: 2040x2060 at y=-100 (y=-1130..+930); Headboard: 2080x220 at y=+1020 (y=+910..+1130) -> total Y=2260
def build():
    parts = []
    platform = s3d.at(
        s3d.material(s3d.box("bed_oak_platform", 2040, 2040, 300), *OAK),
        y=-110,
        z=0,
    )
    mattress = s3d.at(
        s3d.material(s3d.box("bed_king_mattress", 1930, 2030, 260), *MATTRESS),
        y=-100,
        z=300,
    )
    parts.extend([platform, mattress])

    # Deep 220 mm storage headboard at +Y (2080 x 220 x 1140)
    hb_outer = s3d.at(
        s3d.material(s3d.box("bed_storage_headboard", 2080, 220, 1140), *OAK),
        y=1020,
        z=0,
    )
    cut_c = s3d.at(s3d.box("hb_cubby_c", 860, 180, 240), x=0, y=990, z=820)
    cut_l = s3d.at(s3d.box("hb_cubby_l", 520, 180, 240), x=-730, y=990, z=820)
    cut_r = s3d.at(s3d.box("hb_cubby_r", 520, 180, 240), x=730, y=990, z=820)
    headboard = s3d.cut(hb_outer, cut_c, cut_l, cut_r)
    parts.append(headboard)

    # Left & right closed bedside cubby drop-front doors
    for dname, dx in [("headboard_door_l", -730), ("headboard_door_r", 730)]:
        door = s3d.at(
            s3d.material(s3d.box(f"hb_{dname}_panel", 516, 20, 236), *OAK),
            x=dx,
            y=918,
            z=822,
        )
        knob = s3d.at(
            s3d.material(s3d.box(f"hb_{dname}_pull", 100, 14, 16), *BRASS),
            x=dx,
            y=902,
            z=1020,
        )
        grp = s3d.group(f"hb_{dname}_grp", door, knob)
        parts.append(s3d.joint(dname, grp, on=s3d.bbox(headboard, "-Y"), kind="revolute", axis="-X", range=(0, 90)))

    return s3d.assembly("bed_king_headboard_storage", *parts)
