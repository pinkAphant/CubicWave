"""Underslung UAV NaI scintillator sensor pod with rubber shock collars."""
import sand3d as s3d

ALU = ("aluminium", "#A2A8AE")
BLUE = ("painted_metal", "#2E5888")
RUBBER = ("rubber", "#222426")

WIDTH = 310
DEPTH = 210
HEIGHT = 140


def build():
    with s3d.facets(14):
        # Quick-release rail plate at z=0..16
        rail_plate = s3d.at(
            s3d.material(s3d.box("quick_release_rail_plate", WIDTH, DEPTH, 16), *ALU),
            z=0,
        )

        # Twin suspension drop brackets connecting rail plate to detector tube
        bracket_l = s3d.at(
            s3d.material(s3d.box("suspension_bracket_l", 18, 60, 56), *ALU),
            x=-110,
            z=16,
        )
        bracket_r = s3d.at(
            s3d.material(s3d.box("suspension_bracket_r", 18, 60, 56), *ALU),
            x=110,
            z=16,
        )

        # Horizontal cylindrical detector tube (d=124, len=280) centered at z=78
        tube = s3d.at(
            s3d.material(s3d.cylinder("nai_detector_tube", 124, 280), *BLUE),
            x=-140,
            z=78,
            ry=90,
        )

        # Rubber shock-absorber collars at each end of the tube
        collar_l = s3d.at(
            s3d.material(s3d.cylinder("shock_collar_l", 136, 24), *RUBBER),
            x=-140,
            z=78,
            ry=90,
        )
        collar_r = s3d.at(
            s3d.material(s3d.cylinder("shock_collar_r", 136, 24), *RUBBER),
            x=116,
            z=78,
            ry=90,
        )

    return s3d.assembly(
        "geiger_drone_scintillator",
        rail_plate,
        bracket_l,
        bracket_r,
        tube,
        collar_l,
        collar_r,
    )
