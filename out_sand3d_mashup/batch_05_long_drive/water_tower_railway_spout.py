"""Desert railway water tower with hinged locomotive fill spout and iron counterweights (2450x2950x4750 mm)."""
import sand3d as s3d

WOOD = ("oak", "#7A5B3A")
IRON = ("steel", "#44484C")
RUST = ("steel", "#704026")


def build():
    parts = []
    for sx in (-680, 680):
        for sy in (-680, 680):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 165, 165, 2350), *WOOD), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("deck", 2150, 2150, 120), *WOOD), z=2350))
    with s3d.facets(20):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank", 1920, 1580), *WOOD), z=2470))
        parts.append(s3d.at(s3d.material(s3d.cone("roof", 2250, 700, d2=100), *RUST), z=4050))
        # Hinged locomotive fill spout extending out front
        parts.append(s3d.at(s3d.material(s3d.cone("fill_spout", 260, 1380, d2=145), *IRON), y=-920, z=2580, rx=58))
        # Twin hanging iron counterweight cylinders
        for wx in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wt_{wx}", 150, 380), *IRON), x=wx, y=-1020, z=2820))
    asm = s3d.assembly("water_tower_railway_spout", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
