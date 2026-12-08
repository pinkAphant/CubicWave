"""Contoured hardshell guitar travel case with brass latches and leather handle."""
import sand3d as s3d

LEATHER = ("leather", "#222428")
BRASS = ("brass", "#d4a83c")

WIDTH = 440
DEPTH = 1080
HEIGHT = 150


def build():
    parts = []
    # Lower leather case tub (z=0..100)
    lower = s3d.at(
        s3d.material(s3d.box("case_lower", WIDTH, DEPTH, 100), *LEATHER),
        z=0,
    )
    parts.append(lower)

    # Upper contoured lid (z=100..150) hinged along +Y rear edge
    lid = s3d.at(
        s3d.material(s3d.box("case_lid", WIDTH, DEPTH, 50), *LEATHER),
        z=100,
    )
    lid_grp = s3d.group("case_lid_group", lid)
    parts.append(s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(lower, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    # Brass latches on -Y front edge
    with s3d.facets(8):
        for idx, lx in enumerate((-140, 140)):
            latch = s3d.at(
                s3d.material(s3d.box(f"brass_latch_{idx}", 36, 16, 44), *BRASS),
                x=lx,
                y=-DEPTH // 2 - 8,
                z=78,
            )
            parts.append(latch)

        # Leather carry handle on +X side
        handle = s3d.at(
            s3d.material(s3d.box("leather_handle", 24, 180, 24), *LEATHER),
            x=WIDTH // 2 + 12,
            y=0,
            z=38,
        )
        parts.append(handle)

    return s3d.assembly("roadtrip_hardshell_guitar_case", *parts)
