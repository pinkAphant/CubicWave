"""Heavy weathered commercial double-door diner refrigerator with bar handles (1180x760x1920 mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#8C9298")
RUST = ("steel", "#6B4028")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    for sx in (-520, 520):
        for sy in (-300, 300):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}_{sy}", 65, 65, 110), *RUST), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab", 1180, 690, 1810), *STEEL), y=25, z=110))
    # Top louvered compressor grille
    parts.append(s3d.at(s3d.material(s3d.box("top_vent", 1120, 24, 240), *RUST), y=-322, z=1640))
    # Twin vertical doors
    for sx in (-290, 290):
        parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box(f"door_{sx}", 568, 65, 1480), *STEEL), 8), x=sx, y=-342, z=130))
    parts.append(s3d.at(s3d.material(s3d.box("h_l", 26, 48, 360), *CHROME), x=-48, y=-388, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("h_r", 26, 48, 360), *CHROME), x=48, y=-388, z=860))
    asm = s3d.assembly("rusted_fridge_commercial_double", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
