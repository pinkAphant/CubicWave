"""Ceremonial Lunar New Year dragon gateway arch (3000x600x2900mm)."""
import sand3d as s3d

PILLAR = ("painted_metal", "#B81D1D")
DRUM = ("concrete", "#949694")
ROOF = ("oak", "#5A331F")
BRASS = ("brass", "#D6A84A")


def build():
    parts = []
    for sx in (-1250, 1250):
        parts.append(s3d.at(s3d.material(s3d.box(f"drum_{sx}", 420, 420, 320), *DRUM), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"pillar_{sx}", 220, 220, 2280), *PILLAR), x=sx, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("lintel_beam", 2800, 240, 220), *PILLAR), z=2380))
    parts.append(s3d.at(s3d.material(s3d.box("roof_lower", 3000, 600, 140), *ROOF), z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("roof_upper", 2400, 420, 160), *ROOF), z=2740))
    with s3d.facets(8):
        for sx in (-1250, 1250):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"dragon_finial_{sx}", 140), *BRASS), x=sx, z=2760))
    return s3d.assembly("wf_lny_dragon_gateway_arch", *parts)
