"""Cast concrete interlocking canopy leg ballast weight wrapped around a steel tent post."""
import sand3d as s3d

CONCRETE = ("concrete", "#868886")
STEEL = ("steel", "#C4CCD4")
STRAP = ("fabric", "#3A3E44")

W, D, H = 480, 480, 620


def build():
    parts = []
    # Four interlocking concrete ballast blocks at z=0..220
    for i, (bx, by) in enumerate([(-120, -120), (120, -120), (-120, 120), (120, 120)]):
        blk = s3d.at(s3d.material(s3d.box("ballast_block_%d" % i, 240, 240, 220), *CONCRETE), x=bx, y=by, z=0)
        parts.append(blk)

    # Central steel tent post rising to z=620
    with s3d.facets(12):
        post = s3d.at(s3d.material(s3d.cylinder("steel_tent_post", 64, 400), *STEEL), x=0, y=0, z=220)
        parts.append(post)

    # Fabric tie-down strap around post base
    strap = s3d.at(s3d.material(s3d.box("tie_strap", 110, 110, 44), *STRAP), x=0, y=0, z=220)
    parts.append(strap)

    return s3d.assembly("ev_canopy_tent_sandbag_canopy_leg", *parts)
