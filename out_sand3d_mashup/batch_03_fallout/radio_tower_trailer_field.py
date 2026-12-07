"""Skid-mounted military mobile field comms tower (2000x1400x4800mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#4B583E")
ACCENT = ("painted_metal", "#D6A828")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")
BEACON = ("light", "#62FF78")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foundation_pad", 2000, 1400, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("transceiver_box", 680, 520, 740), *MAIN), y=240, z=260))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("lattice_lower", 1320, 2304, d2=680), *MAIN), z=260))
        parts.append(s3d.at(s3d.material(s3d.cone("lattice_upper", 680, 1728, d2=140), *ACCENT), z=2564))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_whip", 44, 508), *STEEL), z=4292))
        parts.append(s3d.at(s3d.material(s3d.sphere("aviation_beacon", 160), *BEACON), z=4660))
    return s3d.assembly("radio_tower_trailer_field", *parts)
