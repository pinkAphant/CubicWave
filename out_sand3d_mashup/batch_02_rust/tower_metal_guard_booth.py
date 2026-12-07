"""Sheet-metal guard booth watchtower with armored skirt and slit roof 2160x2160x4300 mm."""
import sand3d as s3d

FRAME = ("steel", "#3E444A")
DECK = ("painted_metal", "#546068")
ROOF = ("painted_metal", "#7C442B")


def build():
    parts = []
    for sx in (-960, 960):
        for sy in (-960, 960):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 130, 130, 3980), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_f", 1920, 80, 90), *FRAME), y=-960, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_b", 1920, 80, 90), *FRAME), y=960, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_l", 80, 1920, 90), *FRAME), x=-960, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_r", 80, 1920, 90), *FRAME), x=960, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("main_deck", 2160, 2160, 90), *DECK), z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_f", 2040, 160, 960), *DECK), y=-980, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_b", 2040, 160, 960), *DECK), y=980, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_l", 160, 1840, 960), *DECK), x=-980, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_r", 160, 1840, 960), *DECK), x=980, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("lad_l", 50, 60, 2690), *FRAME), x=-240, y=-1110, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lad_r", 50, 60, 2690), *FRAME), x=240, y=-1110, z=0))
    for rz in range(280, 2600, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 480, 40, 36), *FRAME), y=-1110, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 2360, 2360, 90), *ROOF), z=3980))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_peak", 2340, 2340, 220), *ROOF), z=4070))
    return s3d.assembly("tower_metal_guard_booth", *parts)
