"""Vice City C12 electric teal and chrome double glass lobby door."""
import sand3d as s3d

CHROME = ("chrome", "#D0D6DC")
TEAL = ("glass", "#00A896")
DARK = ("painted_metal", "#1B2638")

WIDTH = 1500
DEPTH = 350
HEIGHT = 2150


def build():
    parts = []
    # Chrome threshold and top lintel
    parts.append(s3d.at(s3d.material(s3d.box("chrome_threshold", WIDTH, DEPTH, 40), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_lintel", WIDTH, DEPTH, 120), *CHROME), z=HEIGHT - 120))

    # Flanking chrome side piers
    for side, sx in [("left", -WIDTH // 2 + 60), ("right", WIDTH // 2 - 60)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"chrome_pier_{side}", 120, DEPTH, HEIGHT - 160), *CHROME), x=sx, z=40))

    # Central double glass door leaves (1160 mm wide)
    for side, sx in [("left", -290), ("right", 290)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"teal_glass_leaf_{side}", 560, 24, 1920), *TEAL), x=sx, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"chrome_stile_{side}", 40, 40, 1960), *CHROME), x=sx + (280 if sx > 0 else -280), z=40))
        hx = sx + (220 if sx > 0 else -220)
        parts.append(s3d.at(s3d.material(s3d.box(f"chrome_handle_{side}", 24, 60, 320), *CHROME), x=hx, z=960))

    # Center meeting mullion
    parts.append(s3d.at(s3d.material(s3d.box("center_mullion", 60, 60, 1960), *CHROME), z=40))

    return s3d.assembly("vice_teal_glass_block_door", *parts)
