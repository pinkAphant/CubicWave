"""Heavy export wooden pallet reinforced with galvanized steel corner brackets and runners (1220x1020x155 mm)."""
import sand3d as s3d

OAK = ("oak", "#7C5A38")
GALV = ("brushed_steel", "#969CA2")


def build():
    parts = []
    for sy in (-450, 0, 450):
        parts.append(s3d.at(s3d.material(s3d.box(f"steel_run_{sy}", 1220, 95, 115), *GALV), y=sy, z=0))
    for i in range(6):
        sx = -525 + i * 210
        parts.append(s3d.at(s3d.material(s3d.box(f"plank_{i}", 165, 1020, 32), *OAK), x=sx, z=115))
    for sx in (-605, 605):
        for sy in (-505, 505):
            parts.append(s3d.at(s3d.material(s3d.box(f"corner_{sx}_{sy}", 50, 50, 155), *GALV), x=sx, y=sy, z=0))
    asm = s3d.assembly("wooden_pallet_steel_reinforced", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
