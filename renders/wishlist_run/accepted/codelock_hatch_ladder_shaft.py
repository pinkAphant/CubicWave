"""Cylindrical manhole access shaft hatch with hinged lid and codelock clasp."""
import sand3d as s3d

STEEL = ("steel", "#584032")
RUNG = ("steel", "#787e84")
LID = ("painted_metal", "#9e3226")
LOCK = ("brushed_steel", "#aeb5bc")

W, D, H = 1050, 1050, 420


def build():
    with s3d.facets(18):
        # Flanged steel riser collar seated at z=0 (outer d=1050, inner d=950)
        collar = s3d.at(
            s3d.material(s3d.tube("riser_collar", 1050, 950, 340), *STEEL),
            z=0,
        )
        flange = s3d.at(
            s3d.material(s3d.tube("top_flange", 1050, 950, 24), *STEEL),
            z=340,
        )

    # Two internal steel ladder rungs spanning the 950 mm bore at z=120 and z=240
    rung_1 = s3d.at(
        s3d.material(s3d.box("ladder_rung_1", 950, 36, 24), *RUNG),
        z=120,
    )
    rung_2 = s3d.at(
        s3d.material(s3d.box("ladder_rung_2", 950, 36, 24), *RUNG),
        z=240,
    )

    # Hinged circular painted_metal lid with codelock clasp (top at z=420)
    with s3d.facets(18):
        lid_disc = s3d.at(
            s3d.material(s3d.cylinder("shaft_lid_disc", 940, 40), *LID),
            z=364,
        )
    lid_rib = s3d.at(
        s3d.material(s3d.box("lid_stiffener_rib", 760, 60, 16), *LID),
        z=404,
    )
    clasp = s3d.at(
        s3d.material(s3d.box("codelock_clasp", 120, 80, 36), *LOCK),
        y=-420,
        z=384,
    )
    lid_group = s3d.group("shaft_lid_group", lid_disc, lid_rib, clasp)
    s3d.joint(
        "shaft_lid_hinge",
        lid_group,
        on=s3d.bbox(collar, "+X+Z"),
        kind="revolute",
        axis="Y",
        range=(0, 100),
    )

    return s3d.assembly("codelock_hatch_ladder_shaft", collar, flange, rung_1, rung_2, lid_group)
