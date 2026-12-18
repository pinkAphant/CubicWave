"""Underslung UAV NaI scintillator sensor pod with shock-absorber collars."""
import sand3d as s3d

ALU = ("aluminium", "#A2A8AE")
BLUE = ("painted_metal", "#2E5888")
RUBBER = ("rubber", "#222426")

WIDTH = 310
DEPTH = 210
HEIGHT = 140


def build():
    parts = []
    # Quick-release rail plate at z=116..140 (width 310, depth 210)
    rail_plate = s3d.at(
        s3d.material(s3d.box("qr_rail_plate", WIDTH, DEPTH, 24), *ALU),
        z=HEIGHT - 24,
    )
    parts.append(rail_plate)

    # Twin suspension drop brackets connecting rail plate to detector tube
    with s3d.facets(8):
        for side, sx in [("left", -1), ("right", 1)]:
            bracket = s3d.at(
                s3d.material(s3d.box(f"drop_bracket_{side}", 16, 48, 68), *ALU),
                x=sx * 88,
                z=48,
            )
            parts.append(bracket)

        # Cylindrical detector tube (d=120, z=0..116)
        tube = s3d.at(
            s3d.material(s3d.cylinder("nai_detector_tube", 120, 116), *BLUE),
            z=0,
        )
        # Rubber shock-absorber collars (d=144, z=12..32 and z=76..96)
        collar_lo = s3d.at(
            s3d.material(s3d.cylinder("shock_collar_lo", 144, 20), *RUBBER),
            z=12,
        )
        collar_hi = s3d.at(
            s3d.material(s3d.cylinder("shock_collar_hi", 144, 20), *RUBBER),
            z=76,
        )
        parts.extend([tube, collar_lo, collar_hi])

    return s3d.assembly("geiger_drone_scintillator", *parts)
