"""Backyard half-barrel mini frog pond with lilypads, lotus, and ceramic frog."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
WATER = ("water", "#58B4D4")
LEAF = ("leaf", "#529438")
LOTUS = ("plastic", "#F498B8")
FROG = ("ceramic", "#4E9E3C")

WIDTH = 820
DEPTH = 820
HEIGHT = 480


def build():
    parts = []
    with s3d.facets(12):
        # Oak half-barrel tub seated at z=0 (d=820, h=420)
        tub_outer = s3d.at(
            s3d.material(s3d.cylinder("oak_pond_tub", 820, 420), *OAK),
            z=0,
        )
        tub_cav = s3d.at(
            s3d.cylinder("tub_water_cavity", 720, 360),
            z=80,
        )
        tub = s3d.cut(tub_outer, tub_cav)
        parts.append(tub)

        # Water fill (d=716, z=80..360)
        water = s3d.at(
            s3d.material(s3d.cylinder("pond_water", 716, 280), *WATER),
            z=80,
        )
        parts.append(water)

        # Floating lilypads & lotus flower (top at z=480)
        for i, (lx, ly) in enumerate([(-180, -120), (160, 140), (-140, 180)]):
            pad = s3d.at(
                s3d.material(s3d.cylinder(f"lilypad_{i}", 160, 16), *LEAF),
                x=lx,
                y=ly,
                z=360,
            )
            parts.append(pad)

        lotus = s3d.at(
            s3d.material(s3d.cone("lotus_flower", 90, 104, d2=24), *LOTUS),
            x=160,
            y=140,
            z=376,
        )
        parts.append(lotus)

        # Ceramic frog sitting on lilypad (z=376..480)
        frog_body = s3d.at(
            s3d.material(s3d.sphere("ceramic_frog_body", 110), *FROG),
            x=-180,
            y=-120,
            z=376,
        )
        parts.append(frog_body)

    return s3d.assembly("sd_spring_gazing_decor_ceramic_frog_pond_tub", *parts)
