"""Stylized low-poly high striker crowned with a giant faceted clown head."""
import sand3d as s3d

STEEL = ("steel", "#2A2E35")
RED = ("painted_metal", "#C9342C")
CREAM = ("painted_metal", "#F2ECE0")
GOLD = ("brass", "#D8A84E")
TEAL = ("painted_metal", "#2E86AB")
YELLOW = ("painted_metal", "#E8B84B")


def build():
    parts = []
    with s3d.facets(12):
        # Wide striped mallet box base seated at z=0
        base_box = s3d.at(
            s3d.material(s3d.box("mallet_box_base", 1150, 1450, 420), *RED),
            y=0,
            z=0,
        )
        base_trim = s3d.at(
            s3d.material(s3d.box("mallet_box_trim", 1170, 1470, 60), *CREAM),
            y=0,
            z=360,
        )
        parts.extend([base_box, base_trim])

        # Central steel tower column
        tower_col = s3d.at(
            s3d.material(s3d.box("striker_tower_column", 220, 220, 2600), *STEEL),
            y=120,
            z=420,
        )
        parts.append(tower_col)

        # Giant faceted clown head at top (z=3020..3950)
        clown_head = s3d.at(
            s3d.material(s3d.sphere("clown_head_sphere", 930), *CREAM),
            y=120,
            z=3020,
        )
        clown_nose = s3d.at(
            s3d.material(s3d.sphere("clown_red_nose_bell", 240), *RED),
            y=-320,
            z=3420,
        )
        parts.extend([clown_head, clown_nose])

        # Striped mallet head resting on side cradle
        mallet_shaft = s3d.at(
            s3d.material(s3d.cylinder("mallet_shaft", 56, 1100), *GOLD),
            x=420,
            y=-180,
            z=420,
        )
        mallet_head = s3d.at(
            s3d.material(s3d.cylinder("mallet_head_cylinder", 320, 420), *TEAL),
            x=420,
            y=-180,
            z=1480,
        )
        parts.extend([mallet_shaft, mallet_head])

        # Side target bell & striker pad
        striker_pad = s3d.at(
            s3d.material(s3d.box("striker_foot_pad", 420, 420, 80), *YELLOW),
            x=-420,
            y=-180,
            z=420,
        )
        parts.append(striker_pad)

    return s3d.assembly("ev_high_striker_clown_head_striker", *parts)
