"""sd_bunting_arch_patriotic_mailbox_post — 420x560x1280 mm patriotic mailbox post.

Pine cross-armed post (420x120x1280) with a faceted painted-metal barrel mailbox
(240 dia x 320 long, axis along Y, top at z=1280), a hinged front mail flap
(s3d.joint('mail_flap_hinge', flap, on=s3d.bbox(post, '-Y-Z'), kind='revolute',
axis='X', range=(0, 90))) and a red fabric bunting wrap band around the post.
"""
import sand3d as s3d

PINE = ("pine", "#F4F0EA")
BLUE = ("painted_metal", "#2452B8")
RED = ("fabric", "#D82228")

POST_H = 1280


def build():
    post = s3d.material(s3d.box("post", 120, 120, POST_H), *PINE)
    post = s3d.at(post, z=0)

    # cross arm near the top
    arm = s3d.material(s3d.box("cross_arm", 420, 90, 90), *PINE)
    arm = s3d.at(arm, z=1100)

    # faceted barrel mailbox, axis along Y, top at z=1280
    with s3d.facets(10):
        barrel = s3d.material(s3d.cylinder("mailbox_barrel", 240, 320), *BLUE)
    barrel = s3d.at(barrel, rx=90, y=160, z=1160)

    # hinged front mail flap on the -Y end
    flap = s3d.material(s3d.box("mail_flap", 200, 16, 180), *BLUE)
    flap = s3d.at(flap, y=-168, z=1100)
    s3d.joint("mail_flap_hinge", flap, on=s3d.bbox(post, "-Y-Z"),
              kind="revolute", axis="X", range=(0, 90))

    # red fabric bunting wrap band around the post
    with s3d.facets(10):
        band = s3d.material(s3d.cylinder("bunting_wrap", 170, 120), *RED)
    band = s3d.at(band, z=900)

    return s3d.assembly("sd_bunting_arch_patriotic_mailbox_post",
                        post, arm, barrel, flap, band)
