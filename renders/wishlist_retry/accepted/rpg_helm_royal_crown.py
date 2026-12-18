"""Royal Jeweled Crown: 230x230x180 mm, eight-pointed brass band with velvet cap and gems."""
import sand3d as s3d

BRASS = ("brass", "#E8BE48")
VELVET = ("velvet", "#8C1824")
GEM_R = ("light", "#FF3858")
GEM_B = ("light", "#48A8FF")


def build():
    parts = []
    with s3d.facets(8):
        band = s3d.at(s3d.material(s3d.tube("crown_band", 220, 196, 90), *BRASS), z=0)
        cap = s3d.at(s3d.material(s3d.dome("velvet_cap", 196, 100), *VELVET), z=80)
        parts += [band, cap]
    with s3d.facets(4):
        for i in range(8):
            a = i * 45
            import math
            rad = math.radians(a)
            gx = round(106 * math.cos(rad))
            gy = round(106 * math.sin(rad))
            gem = s3d.at(s3d.material(s3d.box(f"gem_{i}", 22, 22, 22), *(GEM_R if i % 2 == 0 else GEM_B)), x=gx, y=gy, z=40, rz=a)
            parts.append(gem)
    return s3d.assembly("rpg_helm_royal_crown", *parts)
