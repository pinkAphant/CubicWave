"""Vice City C12 art_deco_gold porthole window seated at z=0: cream travertine (#ebe1ce) and brushed brass (#d4a843) Art Deco circular porthole window frame with radiating mullions and sill. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TRAVERTINE = ("concrete", "#EBE1CE")
BRASS = ("brass", "#D4A843")
GLASS = ("glass", "#9FD4E8")


def build():
    parts = []
    # Stepped Art Deco sill at z=0
    parts.append(s3d.material(s3d.box("sill_step_1", 1100, 300, 60), *TRAVERTINE))
    parts.append(s3d.at(s3d.material(s3d.box("sill_step_2", 960, 220, 40), *BRASS), z=60))

    # Circular porthole outer ring (d=1000, centered at z=550)
    with s3d.facets(8):
        outer_ring = s3d.at(s3d.material(s3d.tube("porthole_outer_ring", 1000, 840, 120), *TRAVERTINE), y=60, z=550, rx=90)
        inner_ring = s3d.at(s3d.material(s3d.tube("porthole_inner_ring", 860, 760, 140), *BRASS), y=70, z=550, rx=90)
        glass_disc = s3d.at(s3d.material(s3d.cylinder("porthole_glass", 780, 24), *GLASS), y=12, z=550, rx=90)
        parts.extend([outer_ring, inner_ring, glass_disc])

    # Radiating brass mullions across the porthole
    for i, (mx, mz) in enumerate([(0, 550), (-220, 480), (220, 480), (-220, 620), (220, 620)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"mullion_{i}", 36, 40, 360), *BRASS), x=mx, y=-20, z=mz - 180))

    return s3d.assembly("vice_deco_porthole_window", *parts)
