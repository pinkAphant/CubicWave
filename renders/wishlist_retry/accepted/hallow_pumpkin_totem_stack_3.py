import sand3d as s3d

ORANGE = ("plastic", "#ea580c")
STEEL = ("steel", "#22252a")
GLOW = ("light", "#ffb84d")
OAK = ("oak", "#5c3a21")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("totem_rod", 24, 740), *STEEL), z=0))
        for i, (d, z) in enumerate(((340, 0), (270, 250), (200, 470))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pumpkin_{i}", d), *ORANGE), z=z))
            for side in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.box(f"eye_{i}_{side}", 24, 12, 24), *GLOW), x=side * d * 0.18, y=-d * 0.43, z=z + d * 0.56))
            parts.append(s3d.at(s3d.material(s3d.box(f"grin_{i}", d * 0.4, 12, 18), *GLOW), y=-d * 0.43, z=z + d * 0.28))
            parts.append(s3d.at(s3d.material(s3d.box(f"stem_{i}", 24, 24, 48), *OAK), z=z + d - 8))
    return s3d.assembly("hallow_pumpkin_totem_stack_3", *parts)
