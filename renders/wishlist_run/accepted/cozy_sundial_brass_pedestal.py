"""Cast-stone garden plinth topped with an antique brass gnomon sundial."""
import sand3d as s3d

CONCRETE = ("concrete", "#B8B4AC")
BRASS = ("brass", "#D9AC3C")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("plinth_base", 360, 120), *CONCRETE), z=0)
        column = s3d.at(s3d.material(s3d.cylinder("plinth_column", 240, 520), *CONCRETE), z=120)
        cap = s3d.at(s3d.material(s3d.cylinder("plinth_cap", 320, 60), *CONCRETE), z=640)
        dial = s3d.at(s3d.material(s3d.cylinder("dial_plate", 280, 24), *BRASS), z=700)
        parts.extend([base, column, cap, dial])

    # Triangular gnomon standing on the dial plate
    gnomon = s3d.at(
        s3d.material(s3d.wedge("gnomon", 120, 20, 96), *BRASS),
        z=724,
    )
    parts.append(gnomon)

    return s3d.assembly("cozy_sundial_brass_pedestal", *parts)
