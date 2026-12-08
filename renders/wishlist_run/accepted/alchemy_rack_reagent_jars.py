"""Apothecary Specimen Jar Row with five colorful alchemy crystal jars."""
import sand3d as s3d

WALNUT = ("walnut", "#543622")
GLASS = ("glass", "#D8F2F8")
CRYSTAL_PINK = ("plastic", "#E85878")
CRYSTAL_MINT = ("plastic", "#58D8A8")

WIDTH = 760
DEPTH = 300
HEIGHT = 420


def build():
    parts = []
    # Walnut plinth seated at z=0
    plinth = s3d.at(
        s3d.material(s3d.box("walnut_plinth", WIDTH, DEPTH, 48), *WALNUT),
        z=0,
    )
    parts.append(plinth)

    # Five wide-mouth glass specimen jars with colorful alchemy crystals
    with s3d.facets(10):
        for i in range(5):
            jx = -280 + i * 140
            jar = s3d.at(
                s3d.material(s3d.cylinder(f"specimen_jar_{i}", 104, 220), *GLASS),
                x=jx,
                y=0,
                z=48,
            )
            crystal = s3d.at(
                s3d.material(
                    s3d.cone(f"alchemy_crystal_{i}", 64, 152, d2=12),
                    *(CRYSTAL_PINK if i % 2 == 0 else CRYSTAL_MINT),
                ),
                x=jx,
                y=0,
                z=56,
            )
            parts.extend([jar, crystal])

    return s3d.assembly("alchemy_rack_reagent_jars", *parts)
