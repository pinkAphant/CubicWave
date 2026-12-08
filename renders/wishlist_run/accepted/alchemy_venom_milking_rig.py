"""Serpent Venom Extraction Rig with glowing green venom pool and twin phials."""
import sand3d as s3d

OAK = ("oak", "#6B462A")
GLASS = ("glass", "#D8F2D8")
VENOM = ("light", "#68FF38")
BRASS = ("brass", "#C89844")


def build():
    parts = []
    # Oak base frame seated at z=0
    base = s3d.at(s3d.material(s3d.box("rig_oak_base", 580, 460, 48), *OAK), z=0)
    post_l = s3d.at(s3d.material(s3d.box("rig_post_l", 48, 48, 712), *OAK), x=-250, z=48)
    post_r = s3d.at(s3d.material(s3d.box("rig_post_r", 48, 48, 712), *OAK), x=250, z=48)
    crossbar = s3d.at(s3d.material(s3d.box("rig_crossbar", 548, 48, 48), *OAK), z=712)
    parts.extend([base, post_l, post_r, crossbar])

    # Central glass funnel chalice with glowing green venom pool
    with s3d.facets(10):
        chalice_foot = s3d.at(s3d.material(s3d.cylinder("chalice_foot", 160, 24), *BRASS), z=48)
        chalice_stem = s3d.at(s3d.material(s3d.cylinder("chalice_stem", 48, 120), *BRASS), z=72)
        chalice_bowl = s3d.at(s3d.material(s3d.cone("chalice_bowl", 60, 180, d2=220), *GLASS), z=192)
        venom_pool = s3d.at(s3d.material(s3d.cylinder("venom_pool", 180, 48), *VENOM), z=280)
        parts.extend([chalice_foot, chalice_stem, chalice_bowl, venom_pool])

    # Brass clamp arm holding twin phials
    clamp_arm = s3d.at(s3d.material(s3d.box("brass_clamp_arm", 220, 24, 24), *BRASS), x=160, z=420)
    with s3d.facets(10):
        phial_l = s3d.at(s3d.material(s3d.cylinder("venom_phial_l", 64, 140), *GLASS), x=120, z=280)
        phial_r = s3d.at(s3d.material(s3d.cylinder("venom_phial_r", 64, 140), *GLASS), x=220, z=280)
        parts.extend([clamp_arm, phial_l, phial_r])

    return s3d.assembly("alchemy_venom_milking_rig", *parts)
