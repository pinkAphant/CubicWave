"""Tapered steel lattice wasteland radio relay tower (1800x1800x5600mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#646A6E")
ACCENT = ("painted_metal", "#C83828")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")
BEACON = ("light", "#FF4238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foundation_pad", 1800, 1800, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("transceiver_box", 680, 520, 740), *MAIN), y=240, z=260))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("lattice_lower", 1188, 2688, d2=612), *MAIN), z=260))
        parts.append(s3d.at(s3d.material(s3d.cone("lattice_upper", 612, 2016, d2=140), *ACCENT), z=2948))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_whip", 44, 636), *STEEL), z=4964))
        parts.append(s3d.at(s3d.material(s3d.sphere("aviation_beacon", 160), *BEACON), z=5460))
    return s3d.assembly("radio_tower_lattice_relay", *parts)
