"""Coastal plaza sculpture of twin arching marble dolphins (1380x1380x2180 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#A4A8A8")
MARBLE = ("marble", "#EAE6DD")
WATER = ("water", "#4CA6C8")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []

    # Octagonal stepped concrete & marble fountain plinth (d=1380, z=0..560)
    with s3d.facets(8):
        plinth_1 = s3d.at(
            s3d.material(s3d.cylinder("fountain_plinth_1", 1380, 240), *CONCRETE),
            x=0,
            y=0,
            z=0,
        )
        plinth_2 = s3d.at(
            s3d.material(s3d.cylinder("fountain_plinth_2", 1040, 220), *MARBLE),
            x=0,
            y=0,
            z=238,
        )
        plinth_cap = s3d.at(
            s3d.material(s3d.cylinder("fountain_plinth_cap", 1120, 104), *CONCRETE),
            x=0,
            y=0,
            z=456,
        )
        # Sculpted water-foam swirl & central wave pillar
        water_swirl = s3d.at(
            s3d.material(s3d.cylinder("water_foam_swirl", 760, 160), *WATER),
            x=0,
            y=0,
            z=558,
        )
        wave_pillar = s3d.at(
            s3d.material(s3d.cone("wave_pillar", 320, 1280, d2=140), *WATER),
            x=0,
            y=0,
            z=640,
        )
        parts.extend([plinth_1, plinth_2, plinth_cap, water_swirl, wave_pillar])

    # Twin symmetric curved lofted marble dolphins rising tail-first and meeting beak-to-beak
    with s3d.facets(8):
        for sx in (-1, 1):
            y_off = 0 if sx < 0 else 8
            z_off = 0 if sx < 0 else -6
            dolphin = s3d.material(
                s3d.loft(
                    f"marble_dolphin_{sx}",
                    s3d.at(s3d.ellipse(180, 120), x=sx * 240, y=y_off, z=660 + z_off),
                    s3d.at(s3d.ellipse(260, 220), x=sx * 380, y=y_off, z=1180 + z_off),
                    s3d.at(s3d.ellipse(240, 210), x=sx * 320, y=y_off, z=1620 + z_off),
                    s3d.at(s3d.ellipse(140, 120), x=sx * 140, y=y_off, z=1880 + z_off),
                    s3d.at(s3d.ellipse(70, 60), x=sx * 30, y=y_off, z=1960 + z_off),
                ),
                *MARBLE,
            )
            fluke = s3d.at(
                s3d.material(s3d.box(f"dolphin_fluke_{sx}", 240, 280, 60), *MARBLE),
                x=sx * 240,
                y=0,
                z=640,
                ry=sx * 25,
            )
            fin = s3d.at(
                s3d.material(s3d.box(f"dolphin_dorsal_{sx}", 150, 60, 180), *MARBLE),
                x=sx * 470,
                y=0,
                z=1360,
                ry=-sx * 30,
            )
            parts.extend([dolphin, fluke, fin])

        # Brass maritime compass sphere at z = 2180
        compass_sphere = s3d.at(
            s3d.material(s3d.sphere("compass_sphere", 260), *BRASS),
            x=0,
            y=0,
            z=1880,
        )
        compass_ring = s3d.at(
            s3d.material(s3d.torus("compass_ring", 320, 28), *BRASS),
            x=0,
            y=0,
            z=2006,
            rx=90,
        )
        parts.extend([compass_sphere, compass_ring])

    return s3d.assembly("statue_marble_dolphin_pair", *parts)
