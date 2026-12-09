"""Woven carbon and anodized red industrial electric arc furnace."""
import sand3d as s3d

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
COPPER = ("copper", "#C87533")
STEEL = ("steel", "#343A40")
GLASS = ("glass", "#48CAE4")

WIDTH = 750
DEPTH = 800
HEIGHT = 1300


def build():
    parts = []
    # Base plinth (750 x 800 x 120)
    plinth = s3d.at(s3d.material(s3d.box("furnace_plinth", WIDTH, DEPTH, 120), *STEEL), z=0)
    parts.append(plinth)

    # Main woven carbon furnace body (680 x 720 x 820 at z=120..940)
    body = s3d.at(s3d.material(s3d.box("furnace_body", 680, 720, 820), *CARBON), z=120)
    parts.append(body)

    # Anodized red upper hood (720 x 760 x 240 at z=940..1180)
    hood = s3d.at(s3d.material(s3d.box("furnace_hood", 720, 760, 240), *RED), z=940)
    parts.append(hood)

    # Exhaust chimney (220 x 220 x 120 at z=1180..1300)
    chimney = s3d.at(s3d.material(s3d.box("furnace_chimney", 220, 220, 120), *STEEL), z=1180)
    parts.append(chimney)

    # Glowing cyan viewing port on front (-Y)
    port = s3d.at(s3d.material(s3d.box("furnace_viewing_port", 220, 24, 140), *GLASS), x=0, y=-364, z=520)
    parts.append(port)

    # Copper induction coils on sides (+X / -X)
    with s3d.facets(8):
        for side, cx in [("left", -355), ("right", 355)]:
            coil = s3d.at(s3d.material(s3d.cylinder(f"furnace_coil_{side}", 140, 220), *COPPER), x=cx, y=0, z=420)
            parts.append(coil)

    # Side control box on +X
    ctrl = s3d.at(s3d.material(s3d.box("furnace_control_box", 60, 240, 320), *RED), x=365, y=-180, z=320)
    parts.append(ctrl)

    return s3d.assembly("c12_carbon_electric_furnace", *parts)
