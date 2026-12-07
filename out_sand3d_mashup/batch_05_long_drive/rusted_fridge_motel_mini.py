"""Compact rusted roadside motel mini-fridge with exposed rear condenser coils (520x550x840 mm)."""
import sand3d as s3d

BEIGE = ("painted_metal", "#BEB298")
COIL_BLK = ("steel", "#282A2E")
RUST = ("steel", "#6E4026")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("cabinet", 520, 480, 840), *BEIGE))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("door", 514, 54, 790), *BEIGE), 8), y=-255, z=25))
    parts.append(s3d.at(s3d.material(s3d.box("handle", 180, 28, 22), *RUST), x=-120, y=-286, z=765))
    # Exposed rear black condenser coil grid + compressor drum
    for cz in range(240, 780, 75):
        parts.append(s3d.at(s3d.material(s3d.box(f"coil_{cz}", 420, 16, 14), *COIL_BLK), y=252, z=cz))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("compressor", 160, 140), *COIL_BLK), x=-95, y=190, z=30))
    asm = s3d.assembly("rusted_fridge_motel_mini", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
