"""Standing marble civic angel statue on a fluted plinth (1480x1120x2860 mm)."""
import sand3d as s3d

MARBLE = ("marble", "#ECE8DF")
CONCRETE = ("concrete", "#B4B6B0")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []

    # Square stepped marble pedestal (980x980, z = 0 .. 980)
    ped_base = s3d.at(
        s3d.material(s3d.box("pedestal_base", 980, 980, 240), *CONCRETE),
        x=0,
        y=0,
        z=0,
    )
    ped_shaft = s3d.at(
        s3d.material(s3d.box("pedestal_shaft", 760, 760, 600), *MARBLE),
        x=0,
        y=0,
        z=238,
    )
    ped_cap = s3d.at(
        s3d.material(s3d.box("pedestal_cap", 880, 880, 144), *CONCRETE),
        x=0,
        y=0,
        z=836,
    )
    parts.extend([ped_base, ped_shaft, ped_cap])

    # Solemn blunt-faceted robed marble angel figure (z = 980 .. 2720)
    with s3d.facets(10):
        skirt = s3d.at(
            s3d.material(
                s3d.loft(
                    "angel_robed_skirt",
                    s3d.at(s3d.ellipse(620, 540), z=978),
                    s3d.at(s3d.ellipse(440, 380), z=1520),
                    s3d.at(s3d.ellipse(380, 300), z=1960),
                ),
                *MARBLE,
            ),
            x=0,
            y=0,
            z=0,
        )
        parts.append(skirt)

    torso = s3d.at(
        s3d.material(s3d.box("angel_torso", 400, 260, 480), *MARBLE),
        x=0,
        y=0,
        z=1950,
    )
    head = s3d.at(
        s3d.material(s3d.box("angel_head", 210, 230, 270), *MARBLE),
        x=0,
        y=-20,
        z=2420,
        rx=12,
    )
    praying_arms = s3d.at(
        s3d.material(s3d.box("praying_forearms", 260, 180, 240), *MARBLE),
        x=0,
        y=-235,
        z=2140,
        rx=-20,
    )
    parts.extend([torso, head, praying_arms])

    # Thin gilded brass halo torus tilted behind the crown (z = 2680 .. 2860)
    with s3d.facets(12):
        halo = s3d.at(
            s3d.material(s3d.torus("brass_halo", 240, 28), *BRASS),
            x=0,
            y=90,
            z=2725,
            rx=75,
        )
        halo_post = s3d.at(
            s3d.material(s3d.box("halo_mount", 28, 120, 40), *BRASS),
            x=0,
            y=40,
            z=2640,
        )
        parts.extend([halo, halo_post])

    # Two sweeping layered triangular feather-slab wings arching out to x=+-740, z=2780
    for sx in (-1, 1):
        d_in = 160 if sx < 0 else 150
        d_out = 110 if sx < 0 else 100
        wing_inner = s3d.at(
            s3d.material(s3d.box(f"wing_inner_{sx}", 420, d_in, 820), *MARBLE),
            x=sx * 320,
            y=190,
            z=1940,
            ry=-sx * 28,
        )
        wing_outer = s3d.at(
            s3d.material(s3d.box(f"wing_outer_{sx}", 340, d_out, 740), *MARBLE),
            x=sx * 590,
            y=305,
            z=2060,
            rx=-22,
            ry=-sx * 36,
        )
        parts.extend([wing_inner, wing_outer])

    return s3d.assembly("statue_marble_angel", *parts)
