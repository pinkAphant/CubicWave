"""Large ribbed industrial fuel storage cylinder resting on weathered timber chocks (2250x1120x1240 mm)."""
import sand3d as s3d

RUST_TANK = ("steel", "#704228")
PINE = ("pine", "#8A6D4A")
STEEL = ("steel", "#4C5054")


def build():
    parts = []
    for sx in (-720, 720):
        parts.append(s3d.at(s3d.material(s3d.box(f"chock_{sx}", 190, 1080, 165), *PINE), x=sx, z=0))
    with s3d.facets(24):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_hull", 1040, 2180), *RUST_TANK), x=-1090, z=665, ry=90))
        for rx in (-720, -240, 240, 720):
            parts.append(s3d.at(s3d.material(s3d.torus(f"rib_{rx}", 1058, 36), *STEEL), x=rx, z=665, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("manway", 380, 95), *STEEL), x=0, z=1150))
    asm = s3d.assembly("fuel_tank_bulk_ribbed", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
