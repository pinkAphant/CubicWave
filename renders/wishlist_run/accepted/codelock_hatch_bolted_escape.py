"""Compact square bolted emergency escape hatch with hinged lid."""
import sand3d as s3d

STEEL = ("steel", "#42464B")
ORANGE = ("painted_metal", "#B84A28")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    # Base flange (950 x 950 x 40)
    flange = s3d.at(s3d.material(s3d.box("hatch_base_flange", 950, 950, 40), *STEEL), z=0)
    parts.append(flange)

    # 16 hex bolt heads around perimeter (z=40..56)
    with s3d.facets(6):
        for i, (bx, by) in enumerate([
            (-430, -430), (0, -430), (430, -430),
            (-430, 0), (430, 0),
            (-430, 430), (0, 430), (430, 430),
            (-430, -215), (-430, 215),
            (430, -215), (430, 215),
            (-215, -430), (215, -430),
            (-215, 430), (215, 430),
        ]):
            bolt = s3d.at(s3d.material(s3d.cylinder(f"flange_bolt_{i}", 32, 16), *STEEL), x=bx, y=by, z=40)
            parts.append(bolt)

    # Raised emergency-orange lid (860 x 860 x 160 at z=40..200)
    lid_outer = s3d.at(s3d.material(s3d.box("hatch_lid_outer", 860, 860, 160), *ORANGE), z=40)
    lid_cav = s3d.at(s3d.box("hatch_lid_cav", 780, 780, 140), z=30)
    lid = s3d.cut(lid_outer, lid_cav)

    # Side codelock latch on +X edge (x=430..475, z=40..160)
    latch = s3d.at(s3d.material(s3d.box("hatch_codelock_latch", 45, 140, 120), *BRASS), x=452, y=0, z=40)
    lid_grp = s3d.group("escape_hatch_lid_group", lid, latch)
    s3d.joint(
        "escape_hatch_hinge",
        lid_grp,
        on=s3d.bbox(flange, "+X+Z"),
        kind="revolute",
        axis="Y",
        range=(0, 90),
    )
    parts.append(lid_grp)

    return s3d.assembly("codelock_hatch_bolted_escape", *parts)
