"""Rectangular 9V alkaline battery with dual snap terminals on top (26x18x48 mm)."""
import sand3d as s3d

BLACK = ("plastic", "#1E2024")
GOLD = ("brass", "#D49A3A")
CHROME = ("chrome", "#D4DAE0")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("bat9v_lower", 26, 17, 30), *BLACK), 2),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("bat9v_upper", 26, 17, 14), *GOLD), 2), z=30),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("term_pos", 6, 5), *CHROME), x=-6, z=44))
        parts.append(s3d.at(s3d.material(s3d.cylinder("term_neg", 8, 5), *CHROME), x=6, z=44))
    return s3d.assembly("junk_battery_9v_block", *parts)
