"""Freestanding vintage cast-steel clawfoot roll-top bathtub with brass filler."""
import sand3d as s3d

STEEL_EXT = ("painted_metal", "#3C525C")
CERAMIC = ("ceramic", "#F6F7F8")
BRASS = ("brass", "#CCA03D")


def build():
    parts = []
    # Four sculpted curved brass ball-and-claw feet (z=0..160)
    for fx in (-540, 440):
        for fy in (-240, 240):
            foot = s3d.at(
                s3d.material(s3d.box(f"tub_clawfoot_{fx}_{fy}", 76, 76, 160), *BRASS),
                x=fx,
                y=fy,
                z=0,
            )
            parts.append(foot)

    # Oval lofted deep soaking tub shell (1560 x 760 x 530 at z=150..680, facets(16))
    with s3d.facets(16):
        r0 = s3d.at(s3d.ellipse(1340, 620), x=-60, z=150)
        r1 = s3d.at(s3d.ellipse(1560, 760), x=-60, z=630)
        r2 = s3d.at(s3d.ellipse(1560, 760), x=-60, z=680)
        tub_outer = s3d.material(s3d.loft("clawfoot_tub_outer", r0, r1, r2), *STEEL_EXT)

        c0 = s3d.at(s3d.ellipse(1160, 480), x=-60, z=240)
        c1 = s3d.at(s3d.ellipse(1380, 600), x=-60, z=680)
        tub_cav = s3d.loft("clawfoot_tub_cavity", c0, c1)
        tub = s3d.cut(tub_outer, tub_cav)
        parts.append(tub)

        # Rolled top rim collar
        rim_shell = s3d.material(s3d.extrude("tub_ceramic_rim", s3d.ellipse(1440, 660), 30), *CERAMIC)
        rim_hole = s3d.at(s3d.extrude("tub_rim_hole", s3d.ellipse(1360, 580), 34), x=-60, z=644)
        rim = s3d.cut(s3d.at(rim_shell, x=-60, z=646), rim_hole)
        parts.append(rim)

    # Brass drain + freestanding floor-mounted brass swan-neck tub filler at +X end (reaching x=+840)
    with s3d.facets(8):
        drain = s3d.at(
            s3d.material(s3d.cylinder("tub_brass_drain", 64, 16), *BRASS),
            x=440,
            z=234,
        )
        filler_base = s3d.at(
            s3d.material(s3d.cylinder("tub_filler_base", 96, 24), *BRASS),
            x=792,
            z=0,
        )
        filler_pipe = s3d.at(
            s3d.material(s3d.cylinder("tub_filler_standpipe", 36, 650), *BRASS),
            x=792,
            z=24,
        )
        filler_spout = s3d.at(
            s3d.material(s3d.cylinder("tub_filler_spout", 28, 180), *BRASS),
            x=640,
            z=650,
            ry=90,
        )
        parts.extend([drain, filler_base, filler_pipe, filler_spout])

    return s3d.assembly("bathtub_clawfoot_freestanding", *parts)
