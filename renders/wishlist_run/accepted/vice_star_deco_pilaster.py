"""Vice City C12 star_island deco pilaster seated at z=0: terracotta and ivory stepped Art Deco corner pilaster column with fluted vertical ribs."""
import sand3d as s3d

TERRA = ("ceramic", "#C96A4B")
IVORY = ("ceramic", "#F0E9DC")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Stepped Art Deco base (550 x 550 x 240)
    parts.append(s3d.material(s3d.box("plinth_1", 550, 550, 120), *TERRA))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_2", 470, 470, 120), *IVORY), z=120))

    # Main pilaster shaft (z=240..2040)
    shaft = s3d.at(s3d.material(s3d.box("pilaster_shaft", 380, 380, 1800), *TERRA), z=240)
    parts.append(shaft)

    # Fluted vertical ivory ribs on all 4 faces
    for i, rx in enumerate((-120, 0, 120)):
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_f_{i}", 56, 24, 1720), *IVORY), x=rx, y=-198, z=280))
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_b_{i}", 56, 24, 1720), *IVORY), x=rx, y=198, z=280))
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_l_{i}", 24, 56, 1720), *IVORY), x=-198, y=rx, z=280))
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_r_{i}", 24, 56, 1720), *IVORY), x=198, y=rx, z=280))

    # Brass star medallion on front face
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("star_medallion", 160, 24), *BRASS), y=-200, z=1140, rx=90))

    # Stepped Art Deco capital (z=2040..2400)
    parts.append(s3d.at(s3d.material(s3d.box("capital_1", 460, 460, 120), *IVORY), z=2040))
    parts.append(s3d.at(s3d.material(s3d.box("capital_2", 550, 550, 120), *TERRA), z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("capital_crown", 520, 520, 60), *BRASS), z=2280))

    return s3d.assembly("vice_star_deco_pilaster", *parts)
