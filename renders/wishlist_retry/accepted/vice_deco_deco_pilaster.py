"""Vice City C12 art_deco_gold deco pilaster seated at z=0: cream travertine (#ebe1ce) and brushed brass (#d4a843) stepped Art Deco corner pilaster column with fluted vertical ribs. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TRAVERTINE = ("marble", "#EBE1CE")
BRASS = ("brass", "#D4A843")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.box("plinth_1", 550, 550, 120), *TRAVERTINE))
        parts.append(s3d.at(s3d.material(s3d.box("plinth_2", 440, 440, 100), *BRASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.box("shaft", 360, 360, 1960), *TRAVERTINE), z=220))
        for i in range(8):
            parts.append(s3d.at(s3d.material(s3d.box(f"flute_{i}", 28, 28, 1960), *BRASS), x=-135 + i * 38, y=-188, z=220))
        parts.append(s3d.at(s3d.material(s3d.box("capital_1", 440, 440, 100), *BRASS), z=2180))
        parts.append(s3d.at(s3d.material(s3d.box("capital_2", 550, 550, 120), *TRAVERTINE), z=2280))
    return s3d.assembly("vice_deco_deco_pilaster", *parts)
