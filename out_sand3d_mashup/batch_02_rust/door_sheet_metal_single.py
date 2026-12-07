"""Sheet-metal single base door with corrugated ribs and green codelock 1140x240x2200 mm."""
import sand3d as s3d

STEEL = ("painted_metal", "#546069")
FRAME = ("steel", "#3C4248")
RUST = ("painted_metal", "#8C4C30")
KEYPAD = ("plastic", "#1E2125")
LED = ("light", "#2CE85A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 1140, 240, 48), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 110, 240, 2152), *FRAME), x=-515, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 110, 240, 2152), *FRAME), x=515, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1140, 240, 130), *FRAME), z=2070))
    parts.append(s3d.at(s3d.material(s3d.box("door_leaf", 904, 56, 2010), *STEEL), z=52))
    for rz in range(260, 1880, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_{rz}", 864, 22, 46), *RUST), y=-34, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("codelock", 110, 48, 160), *KEYPAD), x=332, y=-48, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("led_ok", 42, 14, 24), *LED), x=332, y=-72, z=1158))
    return s3d.assembly("door_sheet_metal_single", *parts)
