"""Heavy-duty black steel safari expedition roof rack with wind fairing and 6 legs (1360x1820x220 mm)."""
import sand3d as s3d

BLACK_STEEL = ("painted_metal", "#2A2D30")
RUST = ("steel", "#6B3E26")


def build():
    parts = []
    # 6 heavy gutter legs
    for sx in (-640, 640):
        for sy in (-720, 0, 720):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 28, 42, 105), *BLACK_STEEL), x=sx, y=sy, z=0))
    # Perimeter upper & lower frames
    for rz in (100, 200):
        parts.append(s3d.at(s3d.material(s3d.box(f"rf_{rz}", 1340, 24, 22), *BLACK_STEEL), y=-890, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rb_{rz}", 1340, 24, 22), *BLACK_STEEL), y=890, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rl_{rz}", 24, 1800, 22), *BLACK_STEEL), x=-660, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rr_{rz}", 24, 1800, 22), *BLACK_STEEL), x=660, z=rz))
    # Floor slats
    for cy in range(-750, 751, 250):
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_{cy}", 1300, 26, 14), *RUST), y=cy, z=102))
    # Angled front wind fairing
    parts.append(s3d.at(s3d.material(s3d.box("wind_fairing", 1280, 12, 130), *BLACK_STEEL), y=-905, z=95, rx=-28))
    asm = s3d.assembly("roof_rack_safari_expedition", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
