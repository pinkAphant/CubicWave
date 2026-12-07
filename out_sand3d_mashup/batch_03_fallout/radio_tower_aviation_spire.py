"""Red-and-white striped aviation beacon radio spire (1600x1600x5800mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#C83428")
ACCENT = ("painted_metal", "#EAE6DC")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")
BEACON = ("light", "#FF3828")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foundation_pad", 1600, 1600, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("transceiver_box", 680, 520, 740), *MAIN), y=240, z=260))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("lattice_lower", 1056, 2784, d2=544), *MAIN), z=260))
        parts.append(s3d.at(s3d.material(s3d.cone("lattice_upper", 544, 2088, d2=140), *ACCENT), z=3044))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_whip", 44, 668), *STEEL), z=5132))
        parts.append(s3d.at(s3d.material(s3d.sphere("aviation_beacon", 160), *BEACON), z=5660))
    return s3d.assembly("radio_tower_aviation_spire", *parts)
