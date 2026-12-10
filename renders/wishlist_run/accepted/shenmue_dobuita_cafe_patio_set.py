"""Weathered cedar and slate Dobuita cafe patio with slatted pergola."""
import sand3d as s3d

CEDAR = ("oak", "#6e472b")
SLATE = ("rock", "#3b424c")
LEAF = ("leaf", "#3f7a3a")
POT = ("ceramic", "#8c5a42")


def build():
    parts = []
    # Weathered cedar slatted pergola post and overhead beams
    parts.append(s3d.at(s3d.material(s3d.box("pergola_post", 110, 110, 1600), *CEDAR), x=-320, y=540, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pergola_beam_f", 850, 90, 90), *CEDAR), x=0, y=-320, z=1510))
    parts.append(s3d.at(s3d.material(s3d.box("pergola_beam_b", 850, 90, 90), *CEDAR), x=0, y=540, z=1510))
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"pergola_rafter_{sx}", 70, 960, 70), *CEDAR), x=sx, y=110, z=1440))

    # Low slate-topped cedar cafe table
    parts.append(s3d.at(s3d.material(s3d.box("table_pedestal", 140, 140, 620), *CEDAR), x=0, y=110, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 620, 620, 44), *SLATE), x=0, y=110, z=620))

    # Low bench seat
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat", 680, 320, 60), *CEDAR), x=0, y=-420, z=360))
    for sx in (-260, 260):
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{sx}", 60, 240, 360), *CEDAR), x=sx, y=-420, z=0))

    # Potted shrub
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("shrub_pot", 260, 280), *POT), x=320, y=340, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("shrub_leaf", 340), *LEAF), x=320, y=340, z=240))

    return s3d.assembly("shenmue_dobuita_cafe_patio_set", *parts)
