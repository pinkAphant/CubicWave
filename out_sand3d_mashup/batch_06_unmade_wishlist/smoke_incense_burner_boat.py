"""Carved wooden canoe incense holder with brass inlay and angled incense stick (250x44x56 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
BRASS = ("brass", "#E0B43E")
INCENSE = ("oak", "#B88648")
EMBER = ("light", "#FF6B1A")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("boat_body", 248, 42, 18), *WALNUT), 5),
        s3d.at(s3d.material(s3d.box("ash_groove", 210, 22, 4), *BRASS), z=15),
        s3d.at(s3d.material(s3d.box("incense_stick", 190, 4, 4), *INCENSE), x=-10, z=32, ry=-12),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("ember_tip", 7), *EMBER), x=-102, z=48))
    return s3d.assembly("smoke_incense_burner_boat", *parts)
