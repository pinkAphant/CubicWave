"""Pair of rusted and olive 55-gallon oil drums resting on a low timber shipping skid (1280x720x995 mm)."""
import sand3d as s3d

PINE = ("pine", "#8C6D4A")
DRUM_A = ("painted_metal", "#4C5C3E")
DRUM_B = ("steel", "#704228")


def build():
    parts = []
    # Low wooden drum skid
    for sy in (-280, 0, 280):
        parts.append(s3d.at(s3d.material(s3d.box(f"runner_{sy}", 1280, 90, 95), *PINE), y=sy, z=0))
    for sx in range(-540, 541, 216):
        parts.append(s3d.at(s3d.material(s3d.box(f"deck_{sx}", 155, 720, 26), *PINE), x=sx, z=95))
    with s3d.facets(20):
        for dx, mat in ((-310, DRUM_A), (310, DRUM_B)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drum_{dx}", 572, 875), *mat), x=dx, z=121))
            for hz in (410, 705):
                parts.append(s3d.at(s3d.material(s3d.torus(f"rib_{dx}_{hz}", 576, 18), *mat), x=dx, z=hz))
    asm = s3d.assembly("oil_drum_pallet_pair", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
