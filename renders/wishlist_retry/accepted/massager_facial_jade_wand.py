"""56x42x168 mm vibrating facial roller wand with twin jade oval stone rollers."""
import sand3d as s3d

BRASS = ("brass", "#D6B254")
JADE = ("marble", "#62B078")


def build():
    with s3d.facets(16):
        handle = s3d.at(s3d.material(s3d.cylinder("knurled_handle", 32, 112), *BRASS), z=0)
        fork_stem = s3d.at(s3d.material(s3d.box("fork_stem", 12, 12, 24), *BRASS), z=108)
        fork_bar = s3d.at(s3d.material(s3d.box("fork_bar", 56, 12, 12), *BRASS), z=128)

        # Twin jade oval stone rollers seated on fork arms
        roller_l = s3d.at(
            s3d.material(s3d.cylinder("roller_left", 22, 32), *JADE),
            x=-22, z=136,
        )
        roller_r = s3d.at(
            s3d.material(s3d.cylinder("roller_right", 22, 32), *JADE),
            x=22, z=136,
        )

    return s3d.assembly(
        "massager_facial_jade_wand",
        handle, fork_stem, fork_bar, roller_l, roller_r,
    )
