"""roof_blk_parapet_finial — 700x700x1600 mm matte-black rooftop parapet corner finial with lightning rod spire.

Seated at z=0. Matte black (#22252a) stepped parapet plinth with chamfered crown and brushed
aluminum (#c4cbd1) corner finial: tapered spire, ball collar, and lightning rod reaching z=1600.
"""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
ALU = ("aluminium", "#C4CBD1")


def build():
    parts = []
    # matte black stepped parapet plinth (700 x 700 footprint)
    parts.append(s3d.material(s3d.box("parapet_base", 700, 700, 120), *BLACK))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_step", 620, 620, 120), *BLACK), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_crown", 560, 560, 120), *BLACK), z=240))
    with s3d.facets(8):
        # brushed aluminum corner finial
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_base", 240, 80), *ALU), z=360))
        parts.append(s3d.at(s3d.material(s3d.cone("finial_spire", 180, 420, d2=60), *ALU), z=440))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_ball", 120), *ALU), z=860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lightning_rod", 30, 620), *ALU), z=980))
    return s3d.assembly("roof_blk_parapet_finial", *parts)
