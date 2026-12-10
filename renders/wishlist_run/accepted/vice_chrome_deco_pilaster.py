"""Vice City C12 penthouse_chrome deco pilaster seated at z=0: gloss black (#1a1c20) and mirror chrome (#dce2e8) stepped Art Deco corner pilaster column with fluted vertical ribs. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C20")
CHROME = ("chrome", "#DCE2E8")
GOLD = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("plinth_1", 550, 120), *BLACK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_2", 460, 100), *CHROME), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shaft", 360, 1960), *BLACK), z=220))
        for i in range(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flute_{i}", 44, 1960), *CHROME), x=180, z=220, rz=i * 45))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capital_1", 480, 100), *CHROME), z=2180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("capital_2", 550, 120), *GOLD), z=2280))
    return s3d.assembly("vice_chrome_deco_pilaster", *parts)
