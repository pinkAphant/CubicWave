"""Chrome two-slot retro diner toaster seated on oak serving tray beside a heavy ceramic coffee mug."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
OAK = ("oak", "#946A42")
CERAMIC = ("ceramic", "#F0ECE2")
DARK = ("plastic", "#22252A")


def build():
    parts = []
    # Oak serving tray (340 x 240 x 16 at z=0)
    tray_base = s3d.at(s3d.material(s3d.box("oak_tray_base", 340, 240, 12), *OAK), z=0)
    tray_rim_f = s3d.at(s3d.material(s3d.box("oak_tray_rim_f", 340, 14, 14), *OAK), y=-113, z=12)
    tray_rim_b = s3d.at(s3d.material(s3d.box("oak_tray_rim_b", 340, 14, 14), *OAK), y=113, z=12)
    tray_rim_l = s3d.at(s3d.material(s3d.box("oak_tray_rim_l", 14, 212, 14), *OAK), x=-163, z=12)
    tray_rim_r = s3d.at(s3d.material(s3d.box("oak_tray_rim_r", 14, 212, 14), *OAK), x=163, z=12)
    parts.extend([tray_base, tray_rim_f, tray_rim_b, tray_rim_l, tray_rim_r])

    # Chrome two-slot retro diner toaster (220 x 150 x 190 at z=12, x=-50)
    tx = -50
    with s3d.facets(8):
        toaster_body = s3d.at(s3d.material(s3d.box("chrome_toaster_body", 220, 150, 176), *CHROME), x=tx, z=12)
        parts.append(toaster_body)
        for sy in (-34, 34):
            slot = s3d.at(s3d.material(s3d.box(f"toaster_slot_{sy}", 150, 22, 10), *DARK), x=tx, y=sy, z=184)
            parts.append(slot)
        lever = s3d.at(s3d.material(s3d.box("toaster_lever", 16, 24, 32), *DARK), x=tx + 114, z=110)
        parts.append(lever)

    # Heavy ceramic coffee mug (d=96, h=110 at z=12, x=115)
    with s3d.facets(8):
        mug = s3d.at(s3d.material(s3d.cylinder("ceramic_mug", 96, 110), *CERAMIC), x=115, z=12)
        mug_handle = s3d.at(s3d.material(s3d.torus("ceramic_mug_handle", 64, 14), *CERAMIC), x=165, z=67, rx=90)
        parts.extend([mug, mug_handle])

    return s3d.assembly("diner_toaster_mug_tray", *parts)
