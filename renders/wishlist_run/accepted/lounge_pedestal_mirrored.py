"""Art Deco mirrored chrome square display pedestal seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#d0d8e0")
STEEL = ("steel", "#282c32")


def build():
    parts = []
    # Recessed steel toe kick at z=0..40
    toe_kick = s3d.at(s3d.material(s3d.box("pedestal_toe_kick", 340, 340, 40), *STEEL), z=0)
    parts.append(toe_kick)

    # Mirrored chrome square pedestal body at z=40..880
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.box("pedestal_body", 420, 420, 840), *CHROME), z=40)
        parts.append(body)

    # Top chamfered display cap at z=880..920
    with s3d.facets(4):
        cap = s3d.at(s3d.material(s3d.box("pedestal_top_cap", 420, 420, 40), *CHROME), z=880)
        parts.append(cap)

    return s3d.assembly("lounge_pedestal_mirrored", *parts)
