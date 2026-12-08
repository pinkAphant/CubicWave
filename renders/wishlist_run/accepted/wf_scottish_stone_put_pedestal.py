"""Scottish Highland Games granite Braemar stone-put display plinth."""
import sand3d as s3d

CONCRETE = ("concrete", "#8C8E8C")
ROCK = ("rock", "#5A5E62")


def build():
    parts = []
    # Stepped concrete plinth base seated at z=0
    parts.append(s3d.material(s3d.box("plinth_base", 680, 680, 120), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_column", 420, 420, 620), *CONCRETE), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_cap", 560, 560, 140), *CONCRETE), z=740))

    # Three graduated spherical throwing stones
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("stone_small", 140), *ROCK), x=-160, y=0, z=880))
        parts.append(s3d.at(s3d.material(s3d.sphere("stone_med", 180), *ROCK), x=0, y=0, z=880))
        parts.append(s3d.at(s3d.material(s3d.sphere("stone_large", 220), *ROCK), x=170, y=0, z=880))

    return s3d.assembly("wf_scottish_stone_put_pedestal", *parts)
