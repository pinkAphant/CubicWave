"""Retro alley painted_metal neon bowling pin sign seated at z=0."""
import sand3d as s3d

METAL = ("painted_metal", "#2E343C")
WHITE = ("light", "#FFFFFF")
RED = ("light", "#FF3B30")


def build():
    parts = []
    # Base plinth seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("sign_plinth", 420, 60, 40), *METAL), z=0))
    # Twin vertical support posts
    parts.append(s3d.at(s3d.material(s3d.box("support_post_l", 24, 24, 120), *METAL), x=-120, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("support_post_r", 24, 24, 120), *METAL), x=120, z=40))
    # Backing board
    parts.append(s3d.at(s3d.material(s3d.box("sign_backing", 420, 24, 440), *METAL), z=160))

    # White neon pin outline (bulb, neck, head)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pin_bulb_neon", 220, 20), *WHITE), y=-12, z=240, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pin_neck_neon", 110, 20), *WHITE), y=-12, z=380, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("pin_head_neon", 130), *WHITE), y=10, z=470))

    # Red neon neck stripes
    parts.append(s3d.at(s3d.material(s3d.box("neck_stripe_1", 120, 16, 18), *RED), y=-24, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("neck_stripe_2", 120, 16, 18), *RED), y=-24, z=435))

    return s3d.assembly("neon_sign_bowling_pin", *parts)
