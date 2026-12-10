"""Vice City C12 sunset_neon stucco balcony seated at z=0: deep purple (#3c1e5c) with glowing magenta (#ff2e93) and cyan (#00f0ff) neon curved Art Deco stucco balcony with chrome rail and fluted fascia. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

PURPLE = ("painted_metal", "#3C1E5C")
MAGENTA = ("light", "#FF2E93")
CYAN = ("light", "#00F0FF")
CHROME = ("chrome", "#D8E0E6")
CONCRETE = ("concrete", "#C8C2B8")

WIDTH = 750
DEPTH = 1050
HEIGHT = 2000


def build():
    parts = []
    # Stucco balcony floor slab (z=0..120)
    slab = s3d.material(s3d.box("balcony_slab", WIDTH, DEPTH, 120), *CONCRETE)
    parts.append(s3d.at(slab, z=0))

    # Rear stucco wall (z=120..2000)
    rear_wall = s3d.material(s3d.box("rear_stucco_wall", WIDTH, 120, 1880), *PURPLE)
    parts.append(s3d.at(rear_wall, y=DEPTH // 2 - 60, z=120))

    # Side stucco parapets (z=120..1050)
    for side, sx in [("left", -WIDTH // 2 + 60), ("right", WIDTH // 2 - 60)]:
        parapet = s3d.material(s3d.box(f"side_parapet_{side}", 120, DEPTH - 120, 930), *PURPLE)
        parts.append(s3d.at(parapet, x=sx, y=-60, z=120))

    # Glowing magenta neon fascia band along front edge (z=120..220)
    fascia = s3d.material(s3d.box("magenta_neon_fascia", WIDTH, 30, 100), *MAGENTA)
    parts.append(s3d.at(fascia, y=-DEPTH // 2 + 15, z=120))

    # Chrome front rail (z=980..1050)
    rail = s3d.material(s3d.box("chrome_front_rail", WIDTH - 240, 40, 70), *CHROME)
    parts.append(s3d.at(rail, y=-DEPTH // 2 + 140, z=980))

    # Cyan neon Art Deco fluted columns (z=120..1900)
    with s3d.facets(8):
        for side, sx in [("left", -WIDTH // 2 + 120), ("right", WIDTH // 2 - 120)]:
            col = s3d.material(s3d.cylinder(f"cyan_fluted_column_{side}", 80, 1780), *CYAN)
            parts.append(s3d.at(col, x=sx, y=-DEPTH // 2 + 140, z=120))

    return s3d.assembly("vice_neon_stucco_balcony", *parts)
