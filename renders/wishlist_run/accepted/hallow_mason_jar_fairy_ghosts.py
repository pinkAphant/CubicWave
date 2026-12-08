"""Trio of glowing firefly and ghost mason jars."""
import sand3d as s3d

GLASS = ("glass", "#e6f4f8")
STEEL = ("brushed_steel", "#b8c2cc")
GLOW_GREEN = ("light", "#4ade80")
GLOW_PURPLE = ("light", "#a855f7")
GLOW_ORANGE = ("light", "#f97316")
GHOST = ("ceramic", "#f8fafc")


def build():
    parts = []
    with s3d.facets(8):
        for i, (cx, glow) in enumerate(((-90, GLOW_GREEN), (0, GLOW_PURPLE), (90, GLOW_ORANGE))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jar_{i}_glass", 80, 120), *GLASS), x=cx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jar_{i}_glow", 64, 70), *glow), x=cx, z=10))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jar_{i}_ghost", 24, 34), *GHOST), x=cx, z=45))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jar_{i}_lid", 84, 12), *STEEL), x=cx, z=120))
    return s3d.assembly("hallow_mason_jar_fairy_ghosts", *parts)
