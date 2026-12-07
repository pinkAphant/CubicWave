"""Weathered concrete arched tombstone with carved border and moss tufts (520x160x880mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#6B6E70")
ROCK = ("rock", "#525456")
MOSS = ("moss", "#4A6B38")


def build():
    # Stepped 520x160x120 mm plinth base seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("tombstone_plinth", 520, 160, 120), *CONCRETE), z=0)

    # 440x110x760 mm rounded-top headstone slab (box 540 + arched cylinder top 220 radius = 760)
    slab_body = s3d.at(s3d.material(s3d.box("headstone_slab", 440, 110, 540), *CONCRETE), z=120)
    with s3d.facets(16):
        slab_arch = s3d.at(s3d.material(s3d.cylinder("headstone_arch", 440, 102), *CONCRETE), y=51, z=660, rx=90)

    # Carved recessed rock border frame on front face
    border_l = s3d.at(s3d.material(s3d.box("carved_border_l", 34, 16, 400), *ROCK), x=-160, y=-58, z=200)
    border_r = s3d.at(s3d.material(s3d.box("carved_border_r", 34, 16, 400), *ROCK), x=160, y=-58, z=200)
    border_b = s3d.at(s3d.material(s3d.box("carved_border_b", 286, 16, 34), *ROCK), y=-58, z=166)
    border_t = s3d.at(s3d.material(s3d.box("carved_border_t", 286, 16, 34), *ROCK), y=-58, z=600)

    # Moss tuft accents
    with s3d.facets(8):
        moss_l = s3d.at(s3d.material(s3d.sphere("moss_tuft_l", 60), *MOSS), x=-185, y=-25, z=110)
        moss_r = s3d.at(s3d.material(s3d.sphere("moss_tuft_r", 60), *MOSS), x=175, y=25, z=110)

    return s3d.assembly(
        "sd_tombstone_classic_rip_slab",
        plinth, slab_body, slab_arch,
        border_l, border_r, border_b, border_t,
        moss_l, moss_r,
    )
