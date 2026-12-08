"""Perimeter illumination flare tripwire stake with red signal tubes and brass striker."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
RED = ("painted_metal", "#C43228")
BRASS = ("brass", "#C49A42")


def build():
    with s3d.facets(12):
        # Pointed picket stake seated at z=0 (220x220 footprint)
        base_plate = s3d.at(
            s3d.material(s3d.box("stake_base_plate", 220, 220, 16), *STEEL),
            z=0,
        )
        picket = s3d.at(
            s3d.material(s3d.cone("picket_stake", 36, 520, d2=8), *STEEL),
            z=16,
        )
        # Twin red signal-flare tubes clamped to the stake
        clamp = s3d.at(
            s3d.material(s3d.box("flare_clamp_block", 110, 44, 44), *STEEL),
            x=40,
            z=320,
        )
        flare_l = s3d.at(
            s3d.material(s3d.cylinder("signal_flare_tube_l", 34, 260), *RED),
            x=60,
            y=-34,
            z=280,
        )
        flare_r = s3d.at(
            s3d.material(s3d.cylinder("signal_flare_tube_r", 34, 260), *RED),
            x=60,
            y=34,
            z=280,
        )
        # Brass spring-loaded striker clip
        striker = s3d.at(
            s3d.material(s3d.box("brass_striker_clip", 48, 48, 90), *BRASS),
            x=-34,
            z=420,
        )

    return s3d.assembly(
        "scrap_flare_tripwire_stake",
        base_plate,
        picket,
        clamp,
        flare_l,
        flare_r,
        striker,
    )
