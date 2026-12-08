"""Clear storage tube with red cap and bristling black/white nylon zip-ties."""
import sand3d as s3d

GLASS = ("glass", "#E4F0F5")
RED = ("painted_metal", "#D93838")
BLACK = ("plastic", "#1E2025")
WHITE = ("plastic", "#F2F2EC")


def build():
    with s3d.facets(16):
        tube = s3d.at(s3d.material(s3d.tube("clear_storage_tube", 44, 36, 175), *GLASS), z=0)
        cap = s3d.at(s3d.material(s3d.cylinder("red_cap", 44, 22), *RED), z=175)
    parts = [tube, cap]
    with s3d.facets(4):
        for i, (x, y, h, mat) in enumerate([
            (-8, -6, 58, BLACK), (0, 8, 68, WHITE), (8, -4, 52, BLACK),
            (-4, 0, 74, WHITE), (6, 6, 48, BLACK), (-6, 6, 62, WHITE),
        ]):
            tie = s3d.at(s3d.material(s3d.cylinder(f"zip_tie_{i}", 10, h), *mat), x=x, y=y, z=197 - h)
            parts.append(tie)
    return s3d.assembly("ziptie_bundle_tube", *parts)
