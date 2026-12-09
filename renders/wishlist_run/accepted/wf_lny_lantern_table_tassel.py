"""Miniature tabletop tassel lantern with carved walnut arched stand."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2E1E")
FABRIC = ("fabric", "#D92525")
BRASS = ("brass", "#D6A84A")
GLOW = ("light", "#FFD27D")


def build():
    parts = []
    # Carved walnut arched stand seated at z=0
    base = s3d.at(s3d.material(s3d.box("lantern_stand_base", 220, 220, 24), *WALNUT), z=0)
    post_l = s3d.at(s3d.material(s3d.box("lantern_stand_post_l", 24, 24, 240), *WALNUT), x=-90, z=24)
    post_r = s3d.at(s3d.material(s3d.box("lantern_stand_post_r", 24, 24, 240), *WALNUT), x=90, z=24)
    arch = s3d.at(s3d.material(s3d.box("lantern_stand_arch", 220, 28, 24), *WALNUT), z=264)
    parts.extend([base, post_l, post_r, arch])

    # Suspended 160 mm fabric globe with brass end caps and glowing core
    with s3d.facets(12):
        globe = s3d.at(s3d.material(s3d.sphere("lantern_fabric_globe", 160), *FABRIC), z=104)
        cap_top = s3d.at(s3d.material(s3d.cylinder("lantern_brass_cap_top", 64, 20), *BRASS), z=244)
        cap_bot = s3d.at(s3d.material(s3d.cylinder("lantern_brass_cap_bot", 64, 20), *BRASS), z=84)
        core = s3d.at(s3d.material(s3d.sphere("lantern_glow_core", 110), *GLOW), z=129)
        parts.extend([globe, cap_top, cap_bot, core])

    return s3d.assembly("wf_lny_lantern_table_tassel", *parts)
