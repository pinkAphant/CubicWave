"""Octagonal concrete patio lounge table with recessed steel burner pan, lava rock bed, and glass wind guard."""
import sand3d as s3d

CONCRETE = ("concrete", "#7E8082")
STEEL = ("steel", "#2E3238")
ROCK = ("rock", "#4A3B36")
GLASS = ("glass", "#B8D8E8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lounge_table_base", 620, 120), *CONCRETE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lounge_table_pedestal", 340, 360), *CONCRETE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lounge_table_top", 1350, 140), *CONCRETE), z=480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner_pan", 680, 40), *STEEL), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lava_rock_bed", 560, 30), *ROCK), z=660))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wind_guard", 720, 120), *GLASS), z=690))
    return s3d.assembly("ev_vip_lounge_firepit_lounge_table", *parts)
