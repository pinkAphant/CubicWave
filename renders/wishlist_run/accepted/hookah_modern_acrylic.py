"""Modern cube-vase acrylic box hookah seated at z=0 with glowing underglow base."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
ALU = ("aluminium", "#282c30")
GLOW = ("light", "#48e8ff")
SILICONE = ("rubber", "#23262a")
BOWL = ("ceramic", "#f4f6f8")


def build():
    parts = []
    with s3d.facets(12):
        # Glowing underglow base plate at z=0
        base = s3d.at(s3d.material(s3d.cylinder("glow_base", 210, 16), *GLOW), z=0)
        parts.append(base)

        # Translucent acrylic cube vase (200 x 200 x 220) hollowed inside
        vase_outer = s3d.at(s3d.material(s3d.box("acrylic_vase", 200, 200, 220), *GLASS), z=16)
        vase_cut = s3d.at(s3d.box("vase_cavity", 176, 176, 200), z=32)
        vase = s3d.cut(vase_outer, vase_cut)
        parts.append(vase)

        # Anodized aluminium stem rising through vase to z=480
        stem = s3d.at(s3d.material(s3d.cylinder("alu_stem", 36, 440), *ALU), z=20)
        stem_collar = s3d.at(s3d.material(s3d.cylinder("stem_collar", 56, 24), *ALU), z=236)
        parts.extend([stem, stem_collar])

        # Silicone hose curving from stem base to side
        hose_pts = [
            (0, -18, 60),
            (0, -90, 40),
            (0, -150, 24),
            (0, -180, 24),
        ]
        hose = s3d.material(s3d.wire("silicone_hose", hose_pts, 22), *SILICONE)
        parts.append(hose)

        # Top bowl + mouthpiece reaching z=480
        with s3d.facets(8):
            bowl = s3d.at(s3d.material(s3d.cone("shisha_bowl", 28, 48, d2=64), *BOWL), z=432)
            mouthpiece = s3d.at(s3d.material(s3d.cylinder("mouthpiece", 28, 40), *ALU), z=440)
            parts.extend([bowl, mouthpiece])

    return s3d.assembly("hookah_modern_acrylic", *parts)
