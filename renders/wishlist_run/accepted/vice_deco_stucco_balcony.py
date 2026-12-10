"""Vice City C12 art_deco_gold stucco balcony seated at z=0: cream travertine (#ebe1ce) and brushed brass (#d4a843) curved Art Deco stucco balcony with chrome rail and fluted fascia. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TRAV = ("concrete", "#EBE1CE")
BRASS = ("brass", "#D4A843")
CHROME = ("chrome", "#D8E0E6")
GLASS = ("glass", "#7FC8E6")

W, D, H = 2000, 750, 1050


def build():
    s3d.facets(8)
    parts = []
    # curved stucco balcony floor slab (half-ellipse plan)
    slab = s3d.extrude("balcony_slab", s3d.ellipse(2000, 1500), 120)
    slab = s3d.cut(slab, s3d.at(s3d.box("slab_cut", 2200, 1500, 200), y=-750))
    parts.append(s3d.material(s3d.at(slab, z=0), *TRAV))
    # brass fluted fascia band along the curved edge
    band = s3d.extrude("fluted_fascia", s3d.ellipse(2000, 1500), 60)
    band = s3d.cut(band, s3d.at(s3d.box("band_cut", 2200, 1500, 120), y=-750))
    parts.append(s3d.material(s3d.at(band, z=120), *BRASS))
    # chrome rail: posts + curved top rail
    for i, x in enumerate((-900, -450, 0, 450, 900)):
        parts.append(s3d.material(s3d.at(s3d.cylinder(f"post_{i}", 40, 870), x=x, y=300, z=180), *CHROME))
    rail = s3d.extrude("top_rail", s3d.ellipse(2000, 1500), 40)
    rail = s3d.cut(rail, s3d.at(s3d.box("rail_cut", 2200, 1500, 100), y=-750))
    parts.append(s3d.material(s3d.at(rail, z=1010), *CHROME))
    # glass balustrade panel
    parts.append(s3d.material(s3d.at(s3d.box("glass_panel", 1800, 20, 800), y=300, z=200), *GLASS))
    return s3d.assembly("vice_deco_stucco_balcony", *parts)
