"""Windswept juniper bonsai in a glazed ceramic tray."""
import sand3d as s3d

CERAMIC = ("ceramic", "#2E5B68")
SOIL = ("soil", "#3B281A")
BARK = ("bark", "#5A3820")
LEAF = ("leaf", "#1F6B38")


def build():
    parts = []
    tray = s3d.at(s3d.material(s3d.box("ceramic_tray", 320, 240, 48), *CERAMIC), z=0)
    parts.append(s3d.cut(tray, s3d.at(s3d.box("tray_cavity", 280, 200, 30), z=20)))
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed", 276, 196, 24), *SOIL), z=20))
    with s3d.facets(8):
        trunk = s3d.wire("gnarled_s_curve_trunk", [
            (0, 0, 40), (30, 0, 100), (-20, 0, 160), (25, 0, 220), (0, 0, 270)
        ], 34)
        parts.append(s3d.material(trunk, *BARK))
        for i, (x, y, z, w, d, h) in enumerate([
            (-70, 0, 150, 130, 90, 45), (65, 10, 205, 150, 100, 50),
            (-45, -10, 260, 120, 85, 45), (20, 0, 300, 100, 75, 40)
        ]):
            parts.append(s3d.at(s3d.material(s3d.box(f"layered_foliage_pad_{i}", w, d, h), *LEAF), x=x, y=y, z=z))
    return s3d.assembly("cozy_bonsai_juniper_ceramic", *parts)
