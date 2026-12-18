"""Modern cube-vase acrylic box hookah seated at z=0 with glowing underglow base."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
ALU = ("aluminium", "#282c30")
GLOW = ("light", "#48e8ff")
HOSE = ("rubber", "#23262a")
CLAY = ("ceramic", "#b85c42")


def build():
    parts = []
    with s3d.facets(12):
        # Glowing underglow base ring seated at z=0
        glow_base = s3d.at(s3d.material(s3d.cylinder("glowing_underbase", 180, 18), *GLOW), z=0)
        parts.append(glow_base)

        # Hollowed acrylic cube vase (200 x 200 x 200)
        outer_cube = s3d.at(s3d.material(s3d.box("acrylic_vase", 200, 200, 200), *GLASS), z=18)
        inner_cut = s3d.at(s3d.box("vase_cavity", 176, 176, 184), z=30)
        vase = s3d.cut(outer_cube, inner_cut)
        parts.append(vase)

        # Anodized aluminium stem rising through the vase
        stem = s3d.at(s3d.material(s3d.cylinder("hookah_stem", 34, 260), *ALU), z=20)
        downstem = s3d.at(s3d.material(s3d.cylinder("downstem_collar", 56, 24), *ALU), z=220)
        mouthpiece = s3d.at(s3d.material(s3d.cone("mouthpiece", 28, 64, d2=44), *ALU), z=280)
        parts.extend([stem, downstem, mouthpiece])

        # Clay bowl + glowing coal on top
        bowl = s3d.at(s3d.material(s3d.cone("clay_bowl", 36, 44, d2=64), *CLAY), z=344)
        coal = s3d.at(s3d.material(s3d.cylinder("glowing_coal", 48, 18), *GLOW), z=388)
        parts.extend([bowl, coal])

        # Silicone hose loop resting on the base
        hose = s3d.wire(
            "hose_loop",
            [(18, 0, 220), (110, 0, 140), (150, 0, 24), (110, 0, 12), (50, 0, 12)],
            20,
        )
        parts.append(s3d.material(hose, *HOSE))

    return s3d.assembly("hookah_modern_acrylic", *parts)
