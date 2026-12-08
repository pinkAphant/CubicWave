"""Precision brushed-steel DNA-style box mod with telemetry display and RTA."""
import sand3d as s3d

STEEL = ("brushed_steel", "#687078")
SCREEN = ("light", "#ffaa2b")
BTN = ("chrome", "#bcc4cc")
GLASS = ("glass", "#d6eef4")
COPPER = ("copper", "#d97b46")


def build():
    parts = []
    # Main brushed steel box mod body (42 x 26 x 104 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("mod_body", 42, 26, 104), *STEEL), z=0))

    # Tall amber telemetry display on front face (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("telemetry_screen", 32, 4, 48), *SCREEN), y=-14, z=42))

    # Three chrome adjustment buttons on top
    with s3d.facets(8):
        for i, bx in enumerate((-12, 0, 12)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fire_btn_{i}", 8, 6), *BTN), x=bx, z=104))

    # Glass RTA bubble on top
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rta_base", 22, 8), *BTN), x=-8, z=104))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rta_glass", 20, 26), *GLASS), x=-8, z=112))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rta_cap", 22, 6), *BTN), x=-8, z=138))

    return s3d.assembly("box_mod_dna_screen", *parts)
