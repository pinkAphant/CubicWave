"""Stylized low-poly high striker crowned with a giant faceted clown head."""
import sand3d as s3d

STEEL = ("steel", "#2E323A")
RED = ("painted_metal", "#C9342C")
WHITE = ("painted_metal", "#F2ECE0")
BRASS = ("brass", "#D6A84C")
TEAL = ("painted_metal", "#2A8C82")
GOLD = ("brass", "#E0B84C")


def build():
    parts = []
    with s3d.facets(12):
        # Wide striped mallet box base seated at z=0
        base_box = s3d.at(s3d.material(s3d.box("mallet_box_base", 1150, 1450, 420), *RED), z=0)
        base_trim = s3d.at(s3d.material(s3d.box("mallet_box_trim", 1170, 1470, 60), *WHITE), z=420)
        parts.extend([base_box, base_trim])

        # Central steel tower column
        tower = s3d.at(s3d.material(s3d.box("striker_tower", 220, 220, 2450), *STEEL), z=480)
        parts.append(tower)

        # Side striker lever arm + spring pad
        lever_arm = s3d.at(s3d.material(s3d.box("striker_lever", 420, 80, 80), *BRASS), x=-320, z=680)
        spring_pad = s3d.at(s3d.material(s3d.box("striker_spring_pad", 320, 320, 120), *TEAL), x=-420, z=480)
        parts.extend([lever_arm, spring_pad])

        # Giant faceted clown head at top (z=2930..3950)
        clown_head = s3d.at(s3d.material(s3d.sphere("clown_head", 1020), *WHITE), z=2930)
        clown_nose = s3d.at(s3d.material(s3d.sphere("clown_red_nose", 240), *RED), y=-500, z=3320)
        clown_hat = s3d.at(s3d.material(s3d.cone("clown_top_hat", 560, 320, d2=80), *TEAL), z=3630)
        parts.extend([clown_head, clown_nose, clown_hat])

        # Brass bell target ring at top of tower
        bell_ring = s3d.at(s3d.material(s3d.torus("striker_bell_ring", 360, 48), *GOLD), z=2880)
        parts.append(bell_ring)

    return s3d.assembly("ev_high_striker_clown_head_striker", *parts)
