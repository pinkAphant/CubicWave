"""Pastel pink round-belly mug with curved tail handle and cat-ear lid."""
import sand3d as s3d

PINK = ("ceramic", "#F2C2CE")
LID_PINK = ("ceramic", "#F8ECEE")


def build():
    with s3d.facets(12):
        belly = s3d.at(s3d.material(s3d.cylinder("mug_belly", 94, 80), *PINK), z=0)
        cavity = s3d.at(s3d.cylinder("mug_cavity", 76, 72), z=12)
        body = s3d.cut(belly, cavity)

    with s3d.facets(8):
        handle = s3d.at(s3d.material(s3d.torus("curved_tail_handle", 44, 12), *PINK), x=58, z=40, rx=90)

    with s3d.facets(6):
        lid_disc = s3d.at(s3d.material(s3d.cylinder("cat_ear_lid_disc", 94, 12), *LID_PINK), z=80)
        ear_l = s3d.at(s3d.material(s3d.cone("pointed_cat_ear_l", 26, 34, d2=0), *LID_PINK), x=-22, z=92)
        ear_r = s3d.at(s3d.material(s3d.cone("pointed_cat_ear_r", 26, 34, d2=0), *LID_PINK), x=22, z=92)

    return s3d.assembly("mug_cat_ear_lid", body, handle, lid_disc, ear_l, ear_r)
