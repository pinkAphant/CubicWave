"""salvage_tripod_halogen_flood — 780x780x1780 mm telescoping tripod twin-halogen work floodlight.

Yellow `painted_metal` (#d4a624) tripod stand topped by a T-bar carrying two finned
`painted_metal` (#b82e26) lamp housings with glowing `light` (#fff8e4) lenses.
"""
import sand3d as s3d

YELLOW = ("painted_metal", "#d4a624")
RED = ("painted_metal", "#b82e26")
LENS = ("light", "#fff8e4")
STEEL = ("steel", "#3a3f45")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 26.0},
    "root_extras": {"propRole": "salvage_tripod_floodlight", "socketType": "floor", "contactDots": []},
}


def build():
    parts = []
    # three splayed tripod legs (feet at z=0)
    for i, (fx, fy) in enumerate(((0, -330), (-286, 165), (286, 165))):
        parts.append(s3d.material(s3d.at(s3d.box(f"leg_{i}", 40, 40, 1000), x=fx * 0.55, y=fy * 0.55, z=480, rx=-fy / 4000, ry=fx / 4000), *YELLOW))
        parts.append(s3d.material(s3d.at(s3d.box(f"foot_{i}", 90, 90, 24), x=fx, y=fy, z=0), *STEEL))
    # center mast + T-bar head
    parts.append(s3d.material(s3d.at(s3d.box("mast", 56, 56, 1200), z=560), *YELLOW))
    parts.append(s3d.material(s3d.at(s3d.box("tbar", 780, 60, 60), z=1720), *YELLOW))
    # twin finned lamp housings with glowing lenses
    for i, lx in enumerate((-250, 250)):
        parts.append(s3d.material(s3d.at(s3d.box(f"lamp_{i}", 240, 120, 200), x=lx, z=1520), *RED))
        for j in range(3):
            parts.append(s3d.material(s3d.at(s3d.box(f"fin_{i}_{j}", 250, 16, 160), x=lx, y=-68, z=1540 + j * 60), *RED))
        parts.append(s3d.material(s3d.at(s3d.box(f"lens_{i}", 200, 20, 160), x=lx, y=66, z=1540), *LENS))
    return s3d.assembly("salvage_tripod_halogen_flood", *parts)
