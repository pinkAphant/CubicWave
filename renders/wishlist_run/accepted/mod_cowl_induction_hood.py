"""mod_cowl_induction_hood — 1480x1340x180 mm raised cowl-induction muscle hood panel seated at z=0: painted_metal (#2b4e8a) stamped hood with central raised cowl scoop and chrome (#cfd6dc) hood pins (s3d.facets(10))."""
import sand3d as s3d

PAINT = ("painted_metal", "#2B4E8A")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    panel = s3d.material(s3d.box("hood_panel", 1480, 1340, 40), *PAINT)
    panel = s3d.at(panel, z=0)
    panel = s3d.chamfer(panel, 12)
    parts.append(panel)
    with s3d.facets(10):
        scoop = s3d.material(s3d.box("cowl_scoop", 620, 900, 140), *PAINT)
        scoop = s3d.at(scoop, z=40)
        scoop = s3d.chamfer(scoop, 20)
        parts.append(scoop)
        for i, (px, py) in enumerate(((-620, -560), (620, -560), (-620, 560), (620, 560))):
            pin = s3d.material(s3d.cylinder("hood_pin_%d" % i, 40, 30), *CHROME)
            pin = s3d.at(pin, x=px, y=py, z=40)
            parts.append(pin)
    return s3d.assembly("mod_cowl_induction_hood", *parts)
