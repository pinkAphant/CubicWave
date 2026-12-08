"""Moroccan/Indian stained-glass mosaic hanging lantern with brass filigree."""
import sand3d as s3d

BRASS = ("brass", "#3d3228")
AMBER = ("glass", "#ff9d3b")
RUBY = ("glass", "#d42648")
TURQ = ("glass", "#28b8a6")


def build():
    parts = []
    with s3d.facets(8):
        # Brass base ring seated at z=0
        base_ring = s3d.at(s3d.tube("lantern_base_ring", 180, 140, 24), z=0)
        parts.append(s3d.material(base_ring, *BRASS))

        # 8-facet stained glass mosaic body (z=24..320)
        for i in range(8):
            import math
            ang = i * 45
            rad = 76
            px = int(round(rad * math.cos(math.radians(ang))))
            py = int(round(rad * math.sin(math.radians(ang))))
            if i % 3 == 0:
                mat = AMBER
            elif i % 3 == 1:
                mat = RUBY
            else:
                mat = TURQ
            pane = s3d.at(s3d.box(f"mosaic_pane_{i}", 24, 24, 296), x=px, y=py, z=24)
            parts.append(s3d.material(pane, *mat))

        # Brass top crown cone + finial ring (z=320..520)
        crown = s3d.at(s3d.cone("lantern_crown", 240, 120, d2=40), z=320)
        finial = s3d.at(s3d.torus("lantern_finial_ring", 48, 16), z=472)
        parts.extend([s3d.material(crown, *BRASS), s3d.material(finial, *BRASS)])

    return s3d.assembly("wf_diwali_mosaic_glass_lantern", *parts)
