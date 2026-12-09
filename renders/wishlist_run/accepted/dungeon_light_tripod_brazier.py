"""Iron tripod fire brazier with glowing embers and flames."""
import sand3d as s3d

STEEL = ("steel", "#2A2E34")
EMBER = ("light", "#FF5818")
FLAME = ("light", "#FF9A28")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((0, -280), (-242, 140), (242, 140))):
            parts.append(s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 42, 42, 620), *STEEL), x=lx, y=ly, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"tripod_foot_{i}", 90, 90, 24), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brazier_bowl", 420, 220), *STEEL), z=580))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brazier_rim", 460, 36), *STEEL), z=780))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ember_bed", 380, 120), *EMBER), z=760))
        parts.append(s3d.at(s3d.material(s3d.cone("main_flame", 220, 380, d2=20), *FLAME), z=800))
        parts.append(s3d.at(s3d.material(s3d.cone("side_flame_l", 120, 240, d2=16), *FLAME), x=-110, z=780))
        parts.append(s3d.at(s3d.material(s3d.cone("side_flame_r", 120, 240, d2=16), *FLAME), x=110, z=780))
    return s3d.assembly("dungeon_light_tripod_brazier", *parts)
