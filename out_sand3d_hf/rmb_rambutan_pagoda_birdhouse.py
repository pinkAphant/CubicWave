"""Garden rambutan pagoda birdhouse on a cedar post with carved entry hole, perch peg, and spiky green-tipped roof."""
import sand3d as s3d

CEDAR = ("pine", "#9C6B3F")
CRIMSON = ("painted_metal", "#B61E3A")
LEAF = ("leaf", "#58BA48")
WALNUT = ("walnut", "#5A3620")


def build():
    parts = []
    # Ground anchor base & post at z=0
    base = s3d.at(s3d.material(s3d.box("post_base", 200, 200, 44), *WALNUT), z=0)
    post = s3d.at(s3d.material(s3d.box("garden_post", 84, 84, 1020), *CEDAR), z=44)
    deck = s3d.at(s3d.material(s3d.box("birdhouse_deck", 280, 280, 28), *WALNUT), z=1064)
    parts.extend([base, post, deck])

    # Birdhouse chamber with carved interior cavity and entry hole on -Y
    house_raw = s3d.at(s3d.box("birdhouse_chamber", 220, 220, 240), z=1092)
    house_hollow = s3d.shell(house_raw, 20, open="-Z")
    with s3d.facets(12):
        entry_cut = s3d.at(
            s3d.cylinder("entry_hole_cut", 64, 60),
            x=0,
            y=-100,
            z=1200,
            rx=90,
        )
    house = s3d.material(s3d.cut(house_hollow, entry_cut), *CRIMSON)
    parts.append(house)

    # Perch peg under entry hole (flush/embedded into -110 front wall)
    with s3d.facets(12):
        perch = s3d.at(
            s3d.material(s3d.cylinder("entry_perch_peg", 22, 64), *CEDAR),
            x=0,
            y=-110,
            z=1145,
            rx=90,
        )
        parts.append(perch)

    # Overhanging tiered roof + spiky rambutan finials
    roof_lower = s3d.at(s3d.material(s3d.box("pagoda_roof_lower", 300, 300, 32), *WALNUT), z=1332)
    roof_upper = s3d.at(s3d.material(s3d.box("pagoda_roof_upper", 220, 220, 48), *CRIMSON), z=1364)
    parts.extend([roof_lower, roof_upper])

    with s3d.facets(8):
        for i, (sx, sy) in enumerate([(0, 0), (-75, -75), (75, -75), (-75, 75), (75, 75)]):
            spike = s3d.at(
                s3d.material(s3d.cone(f"pagoda_spike_{i}", 32, 64, d2=12), *LEAF),
                x=sx,
                y=sy,
                z=1412,
            )
            parts.append(spike)

    return s3d.assembly("rmb_rambutan_pagoda_birdhouse", *parts)
