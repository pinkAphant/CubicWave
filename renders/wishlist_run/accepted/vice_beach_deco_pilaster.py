"""Vice City C12 beach_pastel deco pilaster seated at z=0."""
import sand3d as s3d

PASTEL_BLUE = ("painted_metal", "#8EC5E8")
SAND_BEIGE = ("concrete", "#E8D8B8")
CORAL = ("painted_metal", "#E87A7A")
MINT = ("painted_metal", "#7AD6B8")


def build():
    parts = []
    # Stepped Art Deco corner pilaster column with fluted vertical ribs
    parts.append(s3d.material(s3d.box("plinth_1", 550, 550, 120), *SAND_BEIGE))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_2", 440, 440, 100), *PASTEL_BLUE), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("shaft_main", 340, 340, 1960), *SAND_BEIGE), z=220))
    for i, (px, py) in enumerate(((-130, -130), (130, -130), (-130, 130), (130, 130))):
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_{i}", 60, 60, 1900), *PASTEL_BLUE), x=px, y=py, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("capital_1", 420, 420, 90), *MINT), z=2180))
    parts.append(s3d.at(s3d.material(s3d.box("capital_2", 500, 500, 130), *CORAL), z=2270))
    return s3d.assembly("vice_beach_deco_pilaster", *parts)
