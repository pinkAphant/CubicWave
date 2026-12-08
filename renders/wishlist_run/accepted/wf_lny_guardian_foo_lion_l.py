"""Carved granite guardian foo-lion statue seated at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#8C8E8C")
STONE = ("rock", "#7A7D7A")
BROCADE = ("fabric", "#8A2E2E")


def build():
    parts = []
    # Stepped lotus plinth (520 x 680 x 220)
    plinth_1 = s3d.at(s3d.material(s3d.box("plinth_base", 520, 680, 120), *CONCRETE), z=0)
    plinth_2 = s3d.at(s3d.material(s3d.box("plinth_lotus", 440, 580, 100), *CONCRETE), z=120)
    parts.extend([plinth_1, plinth_2])

    with s3d.facets(8):
        # Seated lion body & haunches (z=220..620)
        body = s3d.at(s3d.material(s3d.cylinder("lion_body", 320, 340), *STONE), z=220)
        haunch_l = s3d.at(s3d.material(s3d.sphere("lion_haunch_l", 180), *STONE), x=-130, y=40, z=240)
        haunch_r = s3d.at(s3d.material(s3d.sphere("lion_haunch_r", 180), *STONE), x=130, y=40, z=240)
        mane = s3d.at(s3d.material(s3d.sphere("curled_mane", 340), *STONE), y=-20, z=520)
        head = s3d.at(s3d.material(s3d.sphere("lion_head", 220), *STONE), y=-120, z=620)
        snout = s3d.at(s3d.material(s3d.box("lion_snout", 110, 90, 80), *STONE), y=-220, z=660)
        paw_r = s3d.at(s3d.material(s3d.cylinder("raised_paw", 90, 220), *STONE), x=110, y=-140, z=380)
        ball = s3d.at(s3d.material(s3d.sphere("brocade_ball", 140), *BROCADE), x=110, y=-140, z=220)
        parts.extend([body, haunch_l, haunch_r, mane, head, snout, paw_r, ball])

    return s3d.assembly("wf_lny_guardian_foo_lion_l", *parts)
