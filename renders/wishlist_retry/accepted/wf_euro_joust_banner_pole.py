"""Medieval tournament jousting banner standard with oak pole, iron cross-base, and swallowtail pennant."""
import sand3d as s3d

OAK = ("oak", "#5A3822")
IRON = ("steel", "#343A40")
BLUE = ("fabric", "#28589A")
GOLD = ("brass", "#D4A843")


def build():
    parts = []
    with s3d.facets(8):
        # Iron cross-base seated at z=0
        cross_x = s3d.at(s3d.material(s3d.box("base_cross_x", 480, 64, 24), *IRON), z=0)
        cross_y = s3d.at(s3d.material(s3d.box("base_cross_y", 64, 480, 24), *IRON), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("oak_pole", 48, 2520), *OAK), z=24)
        parts.extend([cross_x, cross_y, pole])

        # Brass collar & spearhead finial
        collar = s3d.at(s3d.material(s3d.cylinder("brass_collar", 64, 36), *GOLD), z=2480)
        finial = s3d.at(s3d.material(s3d.cone("spear_finial", 56, 106, d2=8), *GOLD), z=2516)
        parts.extend([collar, finial])

        # Heraldic swallowtail pennant (180 mm wide, 320 mm tall, 16 mm thick)
        pennant = s3d.at(
            s3d.material(s3d.box("swallowtail_pennant", 180, 16, 320), *BLUE),
            x=114,
            z=2180,
        )
        parts.append(pennant)

        # Gold heraldic cross emblem on pennant
        emb_v = s3d.at(s3d.material(s3d.box("pennant_cross_v", 36, 20, 180), *GOLD), x=114, y=-4, z=2260)
        emb_h = s3d.at(s3d.material(s3d.box("pennant_cross_h", 120, 20, 36), *GOLD), x=114, y=-4, z=2332)
        parts.extend([emb_v, emb_h])

    return s3d.assembly("wf_euro_joust_banner_pole", *parts)
