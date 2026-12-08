"""Spinning wooden Easter egg carousel with six ceramic eggs."""
import sand3d as s3d

PINE = ("pine", "#F2EEE8")
BRASS = ("brass", "#D4A23E")
EGG_BLUE = ("ceramic", "#98D8F4")

WIDTH = 320
DEPTH = 320
HEIGHT = 440


def build():
    with s3d.facets(10):
        base = s3d.at(
            s3d.material(s3d.cylinder("carousel_base", 320, 24), *PINE),
            z=0,
        )
        pole = s3d.at(
            s3d.material(s3d.cylinder("center_pole", 28, 396), *BRASS),
            z=24,
        )
        canopy = s3d.at(
            s3d.material(s3d.cone("top_canopy", 320, 44, d2=48), *PINE),
            z=400,
        )

    with s3d.facets(6):
        tray = s3d.at(
            s3d.material(s3d.cylinder("spinning_tray", 220, 16), *BRASS),
            z=120,
        )
        eggs = []
        for i in range(6):
            import math
            angle = i * (2 * math.pi / 6)
            ex = int(round(80 * math.cos(angle)))
            ey = int(round(80 * math.sin(angle)))
            egg = s3d.at(
                s3d.material(s3d.sphere(f"ceramic_egg_{i}", 48), *EGG_BLUE),
                x=ex,
                y=ey,
                z=136,
            )
            eggs.append(egg)

    spin_group = s3d.group("carousel_spin_group", tray, *eggs)
    s3d.joint(
        "carousel_spin",
        spin_group,
        on=s3d.bbox(pole, "+Z"),
        kind="revolute",
        axis="Z",
        range=(0, 360),
    )

    return s3d.assembly("sd_chick_nest_decor_wooden_egg_carousel", base, pole, canopy, spin_group)
