"""Steel prison cell barred gate with heavy lockbox and frame 1200x220x2200 mm."""
import sand3d as s3d

BAR = ("steel", "#40454C")
FRAME = ("brushed_steel", "#586068")
LOCK = ("painted_metal", "#8A3C2B")
LED = ("light", "#FFAA2B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 1200, 220, 48), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 110, 220, 2152), *FRAME), x=-545, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 110, 220, 2152), *FRAME), x=545, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1200, 220, 130), *FRAME), z=2070))
    parts.append(s3d.at(s3d.material(s3d.box("gate_top_rail", 964, 48, 56), *BAR), z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("gate_mid_rail", 964, 48, 56), *BAR), z=1005))
    parts.append(s3d.at(s3d.material(s3d.box("gate_bot_rail", 964, 48, 56), *BAR), z=52))
    with s3d.facets(8):
        for bx in range(-402, 442, 115):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bar_{bx}", 30, 1970), *BAR), x=bx, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("lock_plate", 190, 66, 280), *LOCK), x=362, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("lock_led", 34, 16, 24), *LED), x=362, y=-36, z=1160))
    return s3d.assembly("door_prison_cell_gate", *parts)
