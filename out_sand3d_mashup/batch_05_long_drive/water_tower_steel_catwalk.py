"""Rusted steel elevated desert water tower with hemispherical bottom, riser, and catwalk (2400x2400x5100 mm)."""
import sand3d as s3d

TANK_BLU = ("painted_metal", "#5C7888")
RUST = ("steel", "#704228")
STEEL = ("steel", "#52565C")


def build():
    parts = []
    with s3d.facets(16):
        for sx in (-740, 740):
            for sy in (-740, 740):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"col_{sx}_{sy}", 145, 2950), *STEEL), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_riser", 360, 2950), *RUST), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("tank_bot", 1850), *TANK_BLU), z=2050))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_mid", 1850, 1380), *TANK_BLU), z=2970))
        parts.append(s3d.at(s3d.material(s3d.cone("tank_roof", 1960, 680, d2=120), *RUST), z=4350))
        # Perimeter catwalk ring + handrail
        parts.append(s3d.at(s3d.material(s3d.tube("catwalk", 2380, 1860, 40), *STEEL), z=2940))
        parts.append(s3d.at(s3d.material(s3d.torus("handrail", 2350, 28), *STEEL), z=3480))
    asm = s3d.assembly("water_tower_steel_catwalk", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
