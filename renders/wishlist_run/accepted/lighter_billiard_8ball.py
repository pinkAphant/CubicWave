"""Glossy black 8-ball novelty table lighter seated at z=0 on chrome ring base with pop-up top striker."""
import sand3d as s3d

BLACK = ("plastic", "#1E2024")
CHROME = ("chrome", "#C0C8D0")
WHITE = ("plastic", "#F4F4F0")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("chrome_ring_base", 74, 12), *CHROME), z=0)
        ball = s3d.at(s3d.material(s3d.sphere("eight_ball_body", 72), *BLACK), z=12)
        # White circular badge inset on top of the 8-ball
        badge = s3d.at(s3d.material(s3d.cylinder("white_badge", 32, 10), *WHITE), z=72)
        striker = s3d.at(s3d.material(s3d.cylinder("striker_stem", 10, 14), *CHROME), z=82)
        flame_tip = s3d.at(s3d.material(s3d.cone("striker_flame", 8, 10, d2=2), *CHROME), z=96)

    return s3d.assembly("lighter_billiard_8ball", base, ball, badge, striker, flame_tip)
