"""Ceiling-mounted retractable yellow industrial air-hose reel with roller guide and coupler."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E8B822")
HOSE_BLACK = ("rubber", "#1D1F22")
BRASS = ("brass", "#D4A43C")
CHROME = ("chrome", "#CED4DC")

W, D, H = 460, 260, 520


def build():
    parts = []
    # Top ceiling mounting plate at z=504..520 (460 x 260 x 16)
    mount_plate = s3d.at(s3d.material(s3d.box("ceiling_mount_plate", 460, 260, 16), *YELLOW), z=504)
    parts.append(mount_plate)

    # Bolted steel U-bracket arms on front/back (+Y/-Y) descending from z=504 down to drum hub z=280
    for side, sy in (("front", -104), ("back", 104)):
        arm = s3d.at(s3d.material(s3d.box(f"u_bracket_arm_{side}", 120, 18, 240), *YELLOW), x=0, y=sy, z=270)
        parts.append(arm)

    # Twin circular drum flanges (d=420 mm, facets(14)) in XZ plane (axle along Y) centered at z=290
    with s3d.facets(14):
        for side, fy in (("front", -74), ("back", 92)):
            flange = s3d.at(
                s3d.material(s3d.cylinder(f"drum_flange_{side}", 420, 18), *YELLOW),
                x=0, y=fy, z=290, rx=90,
            )
            parts.append(flange)

        hose_coil = s3d.at(
            s3d.material(s3d.cylinder("wound_hose_coil", 350, 150), *HOSE_BLACK),
            x=0, y=75, z=290, rx=90,
        )
        drum_axle = s3d.at(
            s3d.material(s3d.cylinder("drum_center_axle", 48, 240), *CHROME),
            x=0, y=120, z=290, rx=90,
        )
        parts.extend([hose_coil, drum_axle])

    # 4-roller guide mouth arm at left-bottom (-X), anchored into front/back U-bracket arms
    guide_arm = s3d.at(s3d.material(s3d.box("guide_mouth_bracket", 160, 224, 52), *YELLOW), x=-130, y=0, z=112)
    parts.append(guide_arm)
    with s3d.facets(8):
        for r_i, rz in enumerate((122, 164)):
            roller = s3d.at(
                s3d.material(s3d.cylinder(f"guide_roller_h_{r_i+1}", 18, 110), *CHROME),
                x=-206, y=55, z=rz, rx=90,
            )
            parts.append(roller)

        hose_tail = s3d.at(
            s3d.material(s3d.cylinder("exiting_hose_tail", 22, 110), *HOSE_BLACK),
            x=-206, y=0, z=48,
        )
        ball_stop = s3d.at(
            s3d.material(s3d.cylinder("hose_ball_stop", 46, 36), *HOSE_BLACK),
            x=-206, y=0, z=64,
        )
        coupler = s3d.at(
            s3d.material(s3d.cylinder("brass_quick_coupler", 28, 48), *BRASS),
            x=-206, y=0, z=0,
        )
        parts.extend([hose_tail, ball_stop, coupler])

    return s3d.assembly("garage_hose_reel_ceiling", *parts)
