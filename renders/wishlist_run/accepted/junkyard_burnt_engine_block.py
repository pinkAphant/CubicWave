"""Stripped rusted V8 cast-iron engine block with eight open cylinder bores."""
import sand3d as s3d

STEEL = ("steel", "#5C4032")
RUST = ("steel", "#704228")
DARK = ("steel", "#2E2420")

WIDTH = 640
DEPTH = 740
HEIGHT = 660


def build():
    parts = []
    # Main lower crankcase (640 x 740 x 260 at z=0)
    crankcase = s3d.at(
        s3d.material(s3d.box("v8_crankcase", WIDTH, DEPTH, 260), *STEEL),
        z=0,
    )
    parts.append(crankcase)

    # Left & right V8 cylinder banks (280 x 740 x 400 at z=260)
    bank_l = s3d.at(
        s3d.material(s3d.box("v8_bank_left", 280, DEPTH, 400), *RUST),
        x=-180,
        z=260,
    )
    bank_r = s3d.at(
        s3d.material(s3d.box("v8_bank_right", 280, DEPTH, 400), *RUST),
        x=180,
        z=260,
    )
    parts.extend([bank_l, bank_r])

    # Central cam tunnel & intake valley (80 x 740 x 220 at z=260)
    valley = s3d.at(
        s3d.material(s3d.box("v8_cam_valley", 80, DEPTH, 220), *DARK),
        z=260,
    )
    parts.append(valley)

    # 8 open cylinder bores (4 per bank) + corroded freeze plugs
    with s3d.facets(12):
        for side, bx in [(-1, -180), (1, 180)]:
            for i in range(4):
                by = -255 + i * 170
                bore = s3d.at(
                    s3d.material(s3d.cylinder(f"bore_{side}_{i}", 110, 240), *DARK),
                    x=bx,
                    y=by,
                    z=430,
                )
                plug = s3d.at(
                    s3d.material(s3d.cylinder(f"freeze_plug_{side}_{i}", 64, 24), *RUST),
                    x=bx + side * 140,
                    y=by,
                    z=130,
                    ry=side * 90,
                )
                parts.extend([bore, plug])

    return s3d.assembly("junkyard_burnt_engine_block", *parts)
