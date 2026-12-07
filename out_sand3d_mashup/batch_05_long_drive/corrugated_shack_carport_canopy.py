"""Open-sided desert roadside carport sun-shelter on 4 timber posts with tin canopy (3200x2600x2550 mm)."""
import sand3d as s3d

PINE = ("pine", "#8C6C48")
GALV = ("brushed_steel", "#959BA2")
RUST = ("steel", "#704228")


def build():
    parts = []
    for sx in (-1420, 1420):
        parts.append(s3d.at(s3d.material(s3d.box(f"pf_{sx}", 120, 120, 2420), *PINE), x=sx, y=-1120, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"pb_{sx}", 120, 120, 2140), *PINE), x=sx, y=1120, z=0))
    # Roof purlins
    for py in (-1120, 0, 1120):
        pz = 2280 - int(py * 0.12)
        parts.append(s3d.at(s3d.material(s3d.box(f"purlin_{py}", 3080, 90, 110), *PINE), y=py, z=pz))
    # Corrugated tin canopy panels (alternating galvanized & rusted sheets)
    for i in range(5):
        px = -1240 + i * 620
        mat = GALV if i % 2 == 0 else RUST
        parts.append(s3d.at(s3d.material(s3d.box(f"sheet_{i}", 605, 2650, 26), *mat), x=px, z=2395, rx=-7))
    asm = s3d.assembly("corrugated_shack_carport_canopy", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
