"""Walnut and crimson-trimmed alchemist writing desk with sliding apothecary drawer and tabletop brass pomegranate orrery."""
import sand3d as s3d

WALNUT = ("walnut", "#56331E")
CRIMSON = ("painted_metal", "#931D30")
BRASS = ("brass", "#D9AA4E")
CERAMIC = ("ceramic", "#B22A3C")

WIDTH = 1100
DEPTH = 600
HEIGHT = 760


def build():
    parts = []
    # Four walnut trestle legs (60 x 60 x 600) at z=0..600
    for lx in (-490, 490):
        for ly in (-240, 240):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"desk_leg_{lx}_{ly}", 60, 60, 600), *WALNUT),
                    x=lx,
                    y=ly,
                    z=0,
                )
            )
    # Cross stretcher rail connecting rear legs at y=240, z=160..200
    parts.append(
        s3d.at(
            s3d.material(s3d.box("desk_stretcher", 980, 40, 40), *WALNUT),
            y=240,
            z=160,
        )
    )

    # Desk apron box with carved drawer bay at z=600..730
    apron_outer = s3d.at(
        s3d.material(s3d.box("desk_apron", WIDTH - 40, DEPTH - 40, 130), *WALNUT),
        z=600,
    )
    bay_cut = s3d.at(
        s3d.box("drawer_bay_cut", 520, DEPTH - 60, 94),
        x=0,
        y=-20,
        z=618,
    )
    apron = s3d.cut(apron_outer, bay_cut)
    parts.append(apron)

    # Top desktop slab (1100 x 600 x 30) at z=730..760
    desktop = s3d.at(
        s3d.material(s3d.box("desk_top_slab", WIDTH, DEPTH, 30), *WALNUT),
        z=730,
    )
    parts.append(desktop)

    # Prismatic sliding drawer
    dr_box = s3d.at(
        s3d.material(s3d.box("desk_drawer_box", 500, DEPTH - 80, 80), *WALNUT),
        x=0,
        y=-10,
        z=622,
    )
    dr_face = s3d.at(
        s3d.material(s3d.box("desk_drawer_face", 512, 20, 90), *CRIMSON),
        x=0,
        y=-((DEPTH - 40) // 2 + 10),
        z=618,
    )
    dr_pull = s3d.at(
        s3d.material(s3d.box("desk_drawer_pull", 110, 20, 20), *BRASS),
        x=0,
        y=-((DEPTH - 40) // 2 + 30),
        z=653,
    )
    dr_grp = s3d.group("alchemist_drawer_grp", dr_box, dr_face, dr_pull)
    parts.append(
        s3d.joint(
            "alchemist_drawer_slide",
            dr_grp,
            on=s3d.bbox(apron, "-Y"),
            kind="prismatic",
            axis="-Y",
            range=(0, 320),
        )
    )

    # Tabletop brass orrery with crimson ceramic pomegranate core at z=760..960
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("orrery_base", 180, 24), *BRASS),
                x=320,
                y=120,
                z=760,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("orrery_stem", 28, 86), *BRASS),
                x=320,
                y=120,
                z=784,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.sphere("orrery_pomegranate_core", 76), *CERAMIC),
                x=320,
                y=120,
                z=870,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.box("orrery_ring_strut", 164, 14, 14), *BRASS),
                x=320,
                y=120,
                z=836,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.torus("orrery_ring_outer", 160, 14), *BRASS),
                x=320,
                y=120,
                z=836,
            )
        )

    return s3d.assembly("pom_alchemist_orrery_desk", *parts)
