"""Twin-bottle track-marshal fire cart with CO2 cylinders and horn hoses."""
import sand3d as s3d

DARK = ("painted_metal", "#26282C")
RED = ("painted_metal", "#C82824")
BLACK = ("rubber", "#1C1E22")
CHROME = ("chrome", "#D0D6DC")


def build():
    parts = []
    # Two-wheel hand truck base frame at z=0
    for sx in (-220, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"wheel_{sx}", 48, 220, 220), *DARK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 520, 420, 24), *DARK), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_l", 32, 32, 920), *DARK), x=-220, y=160, z=244))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_r", 32, 32, 920), *DARK), x=220, y=160, z=244))
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar", 480, 36, 36), *DARK), y=160, z=1144))

    # Twin CO2 cylinders
    with s3d.facets(12):
        for sx in (-110, 110):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"co2_bottle_{sx}", 160, 680), *RED), x=sx, y=-40, z=244))
            parts.append(s3d.at(s3d.material(s3d.cone(f"co2_horn_{sx}", 44, 180, d2=18), *BLACK), x=sx, y=-40, z=924))

    return s3d.assembly("pit_lane_marshal_extinguisher_cart", *parts)
