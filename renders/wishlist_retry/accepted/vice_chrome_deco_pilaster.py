"""Vice City C12 penthouse_chrome deco pilaster seated at z=0.

Gloss black (#1a1c20) and mirror chrome (#dce2e8) stepped Art Deco corner
pilaster column with fluted vertical ribs.
"""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C20")
CHROME = ("chrome", "#DCE2E8")


def build():
    parts = []
    with s3d.facets(8):
        # Stepped base (550 x 550 x 240)
        parts.append(s3d.at(s3d.material(s3d.box("base_step_1", 550, 550, 120), *BLACK), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("base_step_2", 470, 470, 120), *CHROME), z=120))

        # Main black shaft (380 x 380 x 1800)
        parts.append(s3d.at(s3d.material(s3d.box("main_shaft", 380, 380, 1800), *BLACK), z=240))

        # 4 fluted chrome vertical ribs (>= 10 mm thick)
        for i, (fx, fy) in enumerate(((-120, -198), (120, -198), (-120, 198), (120, 198))):
            parts.append(s3d.at(s3d.material(s3d.box(f"flute_{i}", 48, 26, 1720), *CHROME), x=fx, y=fy, z=280))

        # Stepped chrome capital (480 x 480 x 240)
        parts.append(s3d.at(s3d.material(s3d.box("capital_step_1", 440, 440, 120), *CHROME), z=2040))
        parts.append(s3d.at(s3d.material(s3d.box("capital_step_2", 520, 520, 120), *BLACK), z=2160))
        parts.append(s3d.at(s3d.material(s3d.box("capital_crown", 550, 550, 120), *CHROME), z=2280))

    return s3d.assembly("vice_chrome_deco_pilaster", *parts)
