"""Lunar New Year zodiac rooster statue on marble plinth (380x460x900mm)."""
import sand3d as s3d

MARBLE = ("marble", "#EAE6DF")
RED = ("painted_metal", "#C93428")
GOLD = ("painted_metal", "#E0B43E")
BEAK = ("painted_metal", "#E89B2E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("marble_plinth", 320, 340, 180), *MARBLE), z=0))
        # strutting rooster body + head + comb + beak + wattle
        parts.append(s3d.at(s3d.material(s3d.sphere("rooster_body", 220), *RED), z=180))
        parts.append(s3d.at(s3d.material(s3d.sphere("rooster_head", 120), *RED), y=-60, z=360))
        parts.append(s3d.at(s3d.material(s3d.cone("rooster_comb", 60, 90, d2=20), *GOLD), y=-60, z=420))
        parts.append(s3d.at(s3d.material(s3d.cone("rooster_beak", 40, 60, d2=8), *BEAK), y=-110, z=400, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("rooster_wattle", 50), *GOLD), y=-100, z=340))
        # arched tail feathers
        for i, fx in enumerate((-70, 0, 70)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"tail_feather_{i}", 60, 320, d2=16), *GOLD),
                                x=fx, y=90, z=260, rx=-35))
    return s3d.assembly("wf_lny_zodiac_rooster_plinth", *parts)
