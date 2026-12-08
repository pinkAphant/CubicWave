"""Upright oak apple-cider barrel with four steel hoops, brass spigot, and mug tray."""
import sand3d as s3d

OAK = ("oak", "#754B2A")
STEEL = ("steel", "#2E3238")
BRASS = ("brass", "#C99A3B")

WIDTH = 620
DEPTH = 620
HEIGHT = 880


def build():
    with s3d.facets(12):
        # Bilged oak stave barrel (z=0..760)
        barrel = s3d.at(
            s3d.material(s3d.cone("oak_stave_barrel", 480, 760, d2=WIDTH), *OAK),
            z=0,
        )

        # Four riveted steel hoops (z=120..640)
        hoops = []
        with s3d.facets(8):
            for i, hz in enumerate((120, 280, 440, 600)):
                d_hoop = 540 if i in (1, 2) else 510
                hoop = s3d.at(
                    s3d.material(s3d.cylinder(f"steel_hoop_{i}", d_hoop, 24), *STEEL),
                    z=hz,
                )
                hoops.append(hoop)

        # Lower brass pouring spigot (z=140..220)
        spigot = s3d.at(
            s3d.material(s3d.box("brass_pouring_spigot", 44, 80, 44), *BRASS),
            y=-260,
            z=140,
        )

        # Top mug tray (z=760..880)
        tray = s3d.at(
            s3d.material(s3d.box("top_mug_tray", 320, 320, 24), *OAK),
            z=760,
        )
        rim = s3d.at(
            s3d.material(s3d.box("tray_rim", 320, 24, 96), *OAK),
            y=148,
            z=784,
        )

    return s3d.assembly(
        "sd_cider_barrel_spigot_oak_keg",
        barrel,
        *hoops,
        spigot,
        tray,
        rim,
    )
