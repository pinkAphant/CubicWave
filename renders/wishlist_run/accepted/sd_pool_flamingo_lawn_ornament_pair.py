"""Classic pair of pink plastic yard flamingos seated at z=0."""
import sand3d as s3d

MOSS = ("moss", "#528436")
STEEL = ("steel", "#B0B8C0")
PINK = ("plastic", "#FF6A9E")
BEAK = ("plastic", "#2B2D30")


def build():
    parts = []
    # Moss turf base plate (560 x 320 x 24 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("turf_base", 560, 320, 24), *MOSS), z=0))

    with s3d.facets(8):
        # Flamingo 1: upright standing flamingo (left)
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_1_leg", 14, 260), *STEEL), x=-140, y=0, z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_1_body", 150), *PINK), x=-140, y=0, z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_1_neck", 32, 240), *PINK), x=-140, y=0, z=380))
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_1_head", 64), *PINK), x=-140, y=0, z=610))
        parts.append(s3d.at(s3d.material(s3d.wedge("flamingo_1_beak", 28, 28, 48, top=8), *BEAK), x=-140, y=-40, z=620))

        # Flamingo 2: feeding flamingo with bent neck (right)
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_2_leg", 14, 260), *STEEL), x=140, y=0, z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_2_body", 150), *PINK), x=140, y=0, z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_2_neck_up", 32, 140), *PINK), x=140, y=0, z=380))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_2_neck_bend", 32, 120), *PINK), x=140, y=-40, z=480, rx=65))
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_2_head", 64), *PINK), x=140, y=-120, z=420))
        parts.append(s3d.at(s3d.material(s3d.wedge("flamingo_2_beak", 28, 28, 48, top=8), *BEAK), x=140, y=-120, z=380))

    return s3d.assembly("sd_pool_flamingo_lawn_ornament_pair", *parts)
