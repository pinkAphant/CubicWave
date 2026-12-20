"""Clear storage tube with red cap and bristling black/white nylon zip-ties."""
import sand3d as s3d

GLASS = ("glass", "#E4F0F5")
RED = ("painted_metal", "#D93838")
BLACK = ("plastic", "#22252A")
WHITE = ("plastic", "#F2F2EE")


def build():
    with s3d.facets(16):
        tube = s3d.at(s3d.material(s3d.tube("clear_storage_tube", 44, 36, 185), *GLASS), z=0)
        cap = s3d.at(s3d.material(s3d.cylinder("red_cap", 44, 30), *RED), z=185)
    parts = [tube, cap]
    with s3d.facets(4):
        for i, (x, y, mat) in enumerate(((-6, -4, BLACK), (5, 5, WHITE), (0, -7, WHITE), (7, -3, BLACK), (-4, 6, BLACK))):
            tie = s3d.at(s3d.material(s3d.cylinder("zip_tie_%d" % i, 10, 48), *mat), x=x, y=y, z=210)
            parts.append(tie)
    return s3d.assembly("ziptie_bundle_tube", *parts)
