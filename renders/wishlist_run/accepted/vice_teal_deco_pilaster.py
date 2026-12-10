"""Vice City C12 electric teal and chrome stepped Art Deco corner pilaster."""
import sand3d as s3d

TEAL = ("painted_metal", "#00A896")
CHROME = ("chrome", "#D0D6DC")
DARK_TEAL = ("painted_metal", "#007A6E")


def build():
    parts = []
    # Stepped Art Deco base (550 x 550 x 240 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("plinth_1", 550, 550, 120), *TEAL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_2", 470, 470, 120), *CHROME), z=120))

    # Main pilaster shaft (z=240..2160)
    parts.append(s3d.at(s3d.material(s3d.box("pilaster_shaft", 380, 380, 1920), *TEAL), z=240))

    # Fluted vertical chrome ribs on 4 faces
    for i, (fx, fy) in enumerate([(-110, -200), (0, -200), (110, -200), (-110, 200), (0, 200), (110, 200), (-200, -110), (-200, 0), (-200, 110), (200, -110), (200, 0), (200, 110)]):
        if abs(fx) == 200:
            parts.append(s3d.at(s3d.material(s3d.box(f"flute_x_{i}", 24, 48, 1800), *CHROME), x=fx, y=fy, z=240))
        else:
            parts.append(s3d.at(s3d.material(s3d.box(f"flute_y_{i}", 48, 24, 1800), *CHROME), x=fx, y=fy, z=240))

    # Stepped Art Deco capital (z=2160..2400)
    parts.append(s3d.at(s3d.material(s3d.box("capital_1", 460, 460, 120), *CHROME), z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("capital_2", 540, 540, 120), *DARK_TEAL), z=2280))

    return s3d.assembly("vice_teal_deco_pilaster", *parts)
