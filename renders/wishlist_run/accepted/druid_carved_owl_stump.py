"""Carved Wooden Owl Stump 580x580x1180 mm seated at z=0: rooted bark tree stump
sculpted into a wide-eyed owl guardian with moss cap and glowing eyes."""
import sand3d as s3d

BARK = ("bark", "#64462C")
MOSS = ("moss", "#467236")
EYE = ("light", "#FFE45E")
BEAK = ("bark", "#3E2A18")


def build():
    with s3d.facets(8):
        stump = s3d.at(s3d.material(s3d.cone("owl_stump", 580, 900, d2=420), *BARK), z=0)
        moss_cap = s3d.at(s3d.material(s3d.dome("moss_cap", 430, 120), *MOSS), z=900)
        brow = s3d.at(s3d.material(s3d.box("owl_brow", 380, 60, 60), *BARK), y=-190, z=700)
        eye_l = s3d.at(s3d.material(s3d.sphere("owl_eye_l", 90), *EYE), x=-90, y=-195, z=620)
        eye_r = s3d.at(s3d.material(s3d.sphere("owl_eye_r", 90), *EYE), x=90, y=-195, z=620)
        beak = s3d.at(s3d.material(s3d.wedge("owl_beak", 70, 70, 90), *BEAK), y=-215, z=560)
        wing_l = s3d.at(s3d.material(s3d.box("owl_wing_l", 70, 120, 340), *BARK), x=-235, z=300)
        wing_r = s3d.at(s3d.material(s3d.box("owl_wing_r", 70, 120, 340), *BARK), x=235, z=300)
    return s3d.assembly("druid_carved_owl_stump", stump, moss_cap, brow, eye_l, eye_r,
                        beak, wing_l, wing_r)
