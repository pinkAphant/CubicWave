"""Stubby cottage witch broom seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#B8924A")
PURPLE = ("fabric", "#6A3278")
OAK = ("oak", "#63442B")


def build():
    parts = []
    with s3d.facets(10):
        skirt = s3d.at(s3d.cone("broom_bristle_skirt", 260, 220, d2=110), z=0)
        parts.append(s3d.material(skirt, *PINE))
        ribbon = s3d.at(s3d.cylinder("purple_ribbon_wrap", 124, 48), z=210)
        parts.append(s3d.material(ribbon, *PURPLE))
        handle = s3d.at(s3d.cylinder("oak_handle", 34, 702), z=258)
        parts.append(s3d.material(handle, *OAK))
        knot = s3d.at(s3d.sphere("handle_knot", 56), z=904)
        parts.append(s3d.material(knot, *OAK))
    return s3d.assembly("sd_witch_broom_cobweb_sweeper_short", *parts)
