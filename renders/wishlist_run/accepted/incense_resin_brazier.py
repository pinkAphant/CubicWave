"""Pedestal `brass` (#c49c42) resin brazier seated at z=0 with screen mesh top, `light` (#ff641a) ember tablet, and side handle."""
import sand3d as s3d

BRASS = ("brass", "#C49C42")
EMBER = ("light", "#FF641A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("brazier_foot", 108, 14), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brazier_stem", 24, 48), *BRASS), z=14))
        parts.append(s3d.at(s3d.material(s3d.cone("brazier_cup", 44, 48, d2=96), *BRASS), z=62))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ember_tablet", 76, 12), *EMBER), z=104))
        parts.append(s3d.at(s3d.material(s3d.torus("side_handle", 44, 10), *BRASS), x=54, z=86, ry=90))
    return s3d.assembly("incense_resin_brazier", *parts)
