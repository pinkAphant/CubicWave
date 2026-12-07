"""Shop carry tray of 6 chunky 1-quart motor oil bottles."""
import sand3d as s3d

TRAY_TAN = ("plastic", "#C29B68")
COBALT = ("glossy_plastic", "#2255A4")
CRIMSON = ("glossy_plastic", "#C82E28")
GOLD = ("glossy_plastic", "#E0AE20")
CAP_DARK = ("plastic", "#24282C")

TRAY_W = 320
TRAY_D = 220
TRAY_H = 84
WALL_T = 12


def build():
    parts = []
    # Shallow open 6-pack carton tray at z=0..84
    tray_outer = s3d.at(
        s3d.material(s3d.box("oil_carry_tray", TRAY_W, TRAY_D, TRAY_H), *TRAY_TAN),
        z=0,
    )
    tray_cav = s3d.at(
        s3d.box("oil_tray_cavity", TRAY_W - 2 * WALL_T, TRAY_D - 2 * WALL_T, TRAY_H - 12),
        z=12,
    )
    tray = s3d.cut(tray_outer, tray_cav)
    parts.append(tray)

    # 6 angled long-neck oil bottles (2 cobalt, 2 crimson, 2 gold) seated on tray floor z=12
    cols = [
        (-96, -50, COBALT),
        (-96, 50, COBALT),
        (0, -50, CRIMSON),
        (0, 50, CRIMSON),
        (96, -50, GOLD),
        (96, 50, GOLD),
    ]
    with s3d.facets(8):
        for idx, (bx, by, mat) in enumerate(cols, start=1):
            body = s3d.at(
                s3d.material(s3d.box(f"oil_bottle_body_{idx}", 78, 78, 152), *mat),
                x=bx,
                y=by,
                z=12,
            )
            shoulder = s3d.at(
                s3d.material(s3d.cone(f"oil_bottle_shoulder_{idx}", 70, 48, d2=32), *mat),
                x=bx,
                y=by,
                z=164,
            )
            cap = s3d.at(
                s3d.material(s3d.cylinder(f"oil_bottle_cap_{idx}", 34, 28), *CAP_DARK),
                x=bx,
                y=by,
                z=212,
            )
            parts.extend([body, shoulder, cap])

    return s3d.assembly("garage_oil_bottles_pack", *parts)
