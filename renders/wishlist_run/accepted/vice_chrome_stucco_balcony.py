"""Vice City C12 penthouse_chrome stucco balcony seated at z=0: gloss black (#1a1c20) and mirror chrome (#dce2e8) curved Art Deco stucco balcony with chrome rail and fluted fascia. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C20")
CHROME = ("chrome", "#DCE2E8")
STUCCO = ("concrete", "#E8E2D4")
GLOW = ("light", "#FFE4B5")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("balcony_deck", 2000, 120), *BLACK), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("chrome_rail", 1920, 44), *CHROME), z=980))
        parts.append(s3d.at(s3d.material(s3d.torus("chrome_skirt", 2000, 40), *CHROME), z=120))
        for i in range(12):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fluted_fascia_{i}", 60, 980), *STUCCO), x=920, z=120, ry=0, rz=i * 30))
        parts.append(s3d.at(s3d.material(s3d.box("chrome_lantern", 120, 120, 220), *GLOW), x=0, y=920, z=760))
    return s3d.assembly("vice_chrome_stucco_balcony", *parts)
