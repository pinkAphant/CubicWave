"""Vertical hydraulic scrap-metal baler press with twin overhead rams."""
import sand3d as s3d

GREEN = ("painted_metal", "#385E46")
STEEL = ("steel", "#70757A")
YELLOW = ("painted_metal", "#D4A624")
DARK = ("steel", "#22262A")

W, D, H = 1100, 920, 1750


def build():
    parts = []
    # Base skid plate at z=0
    skid = s3d.at(s3d.material(s3d.box("baler_skid_base", 1100, 920, 40), *DARK), z=0)
    parts.append(skid)

    # Tall green box chamber (z=40..1520)
    chamber_outer = s3d.at(s3d.material(s3d.box("baler_chamber", 1060, 880, 1480), *GREEN), z=40)
    chamber_cut = s3d.at(s3d.box("baler_chamber_cavity", 940, 760, 1360), z=40)
    chamber = s3d.cut(chamber_outer, chamber_cut)
    parts.append(chamber)

    # Front latched ejection door (inset on -Y)
    door = s3d.at(s3d.material(s3d.box("baler_eject_door", 920, 24, 1340), *STEEL), x=0, y=-430, z=60)
    latch = s3d.at(s3d.material(s3d.box("baler_door_latch", 60, 30, 140), *YELLOW), x=380, y=-445, z=720)
    parts.extend([door, latch])

    # Twin overhead steel hydraulic rams + top ram head (z=1520..1750)
    top_head = s3d.at(s3d.material(s3d.box("baler_ram_head", 1060, 880, 110), *GREEN), z=1520)
    parts.append(top_head)
    with s3d.facets(12):
        for i, rx in enumerate((-280, 280)):
            ram = s3d.at(s3d.material(s3d.cylinder(f"baler_hydraulic_ram_{i}", 110, 120), *STEEL), x=rx, y=0, z=1630)
            parts.append(ram)

    # Side yellow control lever box
    ctrl_box = s3d.at(s3d.material(s3d.box("baler_control_box", 120, 220, 260), *YELLOW), x=540, y=0, z=920)
    with s3d.facets(8):
        lever = s3d.at(s3d.material(s3d.cylinder("baler_control_lever", 24, 140), *DARK), x=600, y=0, z=1040, ry=35)
    parts.extend([ctrl_box, lever])

    return s3d.assembly("recycler_scrap_baler_press", *parts)
