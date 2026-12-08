"""Swamp Frog Idol Shrine: moss-covered rock plinth with squatting stone frog and brass eyes."""
import sand3d as s3d

MOSS = ("moss", "#446E36")
ROCK = ("rock", "#646A64")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        # Plinth base (720 x 740 x 220)
        plinth = s3d.at(s3d.material(s3d.box("plinth_base", 720, 740, 220), *ROCK), z=0)
        plinth_top = s3d.at(s3d.material(s3d.box("plinth_cap", 620, 640, 60), *MOSS), z=220)
        parts.extend([plinth, plinth_top])

        # Plump squatting stone frog statue (z = 280 .. 1140)
        frog_body = s3d.at(s3d.material(s3d.sphere("frog_body", 480), *ROCK), z=280)
        frog_head = s3d.at(s3d.material(s3d.sphere("frog_head", 340), *ROCK), z=640)
        frog_muzzle = s3d.at(s3d.material(s3d.box("frog_muzzle", 260, 140, 110), *ROCK), y=-150, z=680)
        frog_leg_l = s3d.at(s3d.material(s3d.sphere("frog_hind_leg_l", 220), *MOSS), x=-190, y=40, z=280)
        frog_leg_r = s3d.at(s3d.material(s3d.sphere("frog_hind_leg_r", 220), *MOSS), x=190, y=40, z=280)
        frog_eye_l = s3d.at(s3d.material(s3d.sphere("frog_eye_l", 90), *BRASS), x=-95, y=-110, z=880)
        frog_eye_r = s3d.at(s3d.material(s3d.sphere("frog_eye_r", 90), *BRASS), x=95, y=-110, z=880)
        parts.extend([frog_body, frog_head, frog_muzzle, frog_leg_l, frog_leg_r, frog_eye_l, frog_eye_r])

    return s3d.assembly("totem_swamp_frog_idol", *parts)
