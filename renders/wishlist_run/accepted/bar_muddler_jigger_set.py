"""Circular walnut bar tool stand holding muddler, double copper jigger, and strainer."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
COPPER = ("copper", "#BC7642")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    with s3d.facets(12):
        # Circular walnut stand seated at z=0
        stand = s3d.at(s3d.material(s3d.cylinder("bar_tool_stand", 140, 24), *WALNUT), z=0)
        parts.append(stand)

        # Turned wood muddler leaning in holder
        holder = s3d.at(s3d.material(s3d.cylinder("muddler_holder", 36, 48), *WALNUT), x=-38, y=22, z=24)
        muddler = s3d.at(s3d.material(s3d.cylinder("wood_muddler", 22, 160), *WALNUT), x=-38, y=22, z=40)
        parts.extend([holder, muddler])

        # Double copper jigger (two truncated cones joined at narrow waist)
        with s3d.facets(8):
            jbot = s3d.at(s3d.material(s3d.cone("jigger_lower", 24, 56, d2=20), *COPPER), x=18, y=-22, z=24)
            jtop = s3d.at(s3d.material(s3d.cone("jigger_upper", 20, 56, d2=44), *COPPER), x=18, y=-22, z=80)
            parts.extend([jbot, jtop])

        # Steel bar strainer resting on stand rim
        strainer = s3d.at(s3d.material(s3d.cylinder("bar_strainer", 72, 10), *STEEL), x=24, y=28, z=24)
        parts.append(strainer)

    return s3d.assembly("bar_muddler_jigger_set", *parts)
