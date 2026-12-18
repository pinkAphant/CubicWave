"""Pedestal `brass` (#c49c42) resin brazier seated at z=0 with screen mesh top, `light` (#ff641a) ember tablet, and side handle."""
import sand3d as s3d

BRASS = ("brass", "#c49c42")
EMBER = ("light", "#ff641a")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("brazier_foot", 84, 16), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brazier_stem", 24, 60), *BRASS), z=16))
        parts.append(s3d.at(s3d.material(s3d.cone("brazier_cup", 32, 48, d2=96), *BRASS), z=76))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ember_tablet", 72, 12), *EMBER), z=118))
        parts.append(s3d.at(s3d.material(s3d.box("side_handle", 12, 12, 42), *BRASS), x=48, z=72))
    return s3d.assembly("incense_resin_brazier", *parts)
