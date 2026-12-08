"""Hanging ceramic cauldron tea-light warmer on a curved C-hook stand."""
import sand3d as s3d

STEEL = ("steel", "#1E2226")
CERAMIC = ("ceramic", "#27272A")
FLAME = ("light", "#FFB84D")


def build():
    parts = []
    with s3d.facets(8):
        # Weighted steel base plate seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("stand_base", 110, 14), *STEEL), z=0)
        # Curved C-hook stand: vertical post + horizontal arm + hanging hook
        post = s3d.at(s3d.material(s3d.cylinder("stand_post", 16, 206), *STEEL), x=58, z=14)
        arm = s3d.at(s3d.material(s3d.cylinder("stand_arm", 14, 116), *STEEL), x=58, z=206, ry=90)
        hook = s3d.at(s3d.material(s3d.cylinder("stand_hook", 14, 28), *STEEL), x=-42, z=180)
        parts.extend([base, post, arm, hook])

        # Suspended mini ceramic cauldron (hollowed with s3d.shell)
        cauldron_outer = s3d.at(s3d.cylinder("cauldron_outer", 104, 76), x=-42, z=104)
        cauldron = s3d.shell(cauldron_outer, 10, open="+Z")
        parts.append(s3d.material(cauldron, *CERAMIC))

        # Glowing tea-light cradle inside cauldron
        cradle = s3d.at(s3d.material(s3d.cylinder("tealight_cradle", 48, 12), *STEEL), x=-42, z=114)
        flame = s3d.at(s3d.material(s3d.cylinder("tealight_flame", 24, 24), *FLAME), x=-42, z=126)
        parts.extend([cradle, flame])

    return s3d.assembly("hallow_cauldron_tea_warmer", *parts)
