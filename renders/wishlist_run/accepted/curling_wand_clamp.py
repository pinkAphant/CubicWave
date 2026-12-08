"""Spring-clamp curling iron resting on its fold-out chrome wire safety stand."""
import sand3d as s3d

CHROME = ("chrome", "#D4DAE0")
CERAMIC = ("ceramic", "#D9889A")
PLASTIC = ("plastic", "#2C3038")


def build():
    # Fold-out chrome wire safety stand seated flush at z=0
    stand_l = s3d.at(s3d.material(s3d.box("stand_left", 10, 48, 10), *CHROME), x=-150, z=0)
    stand_r = s3d.at(s3d.material(s3d.box("stand_right", 10, 48, 10), *CHROME), x=150, z=0)
    stand_bar = s3d.at(s3d.material(s3d.box("stand_bar", 300, 10, 10), *CHROME), x=0, y=19, z=0)

    # Main plastic handle (310 x 48 x 54 mm)
    handle = s3d.at(s3d.material(s3d.box("handle_body", 190, 48, 54), *PLASTIC), x=-60, z=0)
    clamp = s3d.at(s3d.material(s3d.box("spring_clamp", 140, 16, 16), *PLASTIC), x=-40, y=-16, z=19)

    # Ceramic 25 mm barrel + chrome clamp collar
    with s3d.facets(12):
        barrel = s3d.at(s3d.material(s3d.cylinder("ceramic_barrel", 25, 120), *CERAMIC), x=35, z=27, ry=90)
        collar = s3d.at(s3d.material(s3d.cylinder("clamp_collar", 34, 24), *CHROME), x=35, z=27, ry=90)

    return s3d.assembly(
        "curling_wand_clamp",
        stand_l,
        stand_r,
        stand_bar,
        handle,
        clamp,
        barrel,
        collar,
    )
