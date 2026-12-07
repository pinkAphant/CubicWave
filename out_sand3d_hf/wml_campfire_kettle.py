"""Camping tripod kettle setup with stone fire ring, glowing ember bed, steel tripod, and enameled watermelon-green kettle."""
import math
import sand3d as s3d

ROCK = ("rock", "#6B7075")
BARK = ("bark", "#4A3222")
LIGHT = ("light", "#FF7A2E")
STEEL = ("steel", "#3B4046")
RIND_DARK = ("painted_metal", "#1F5E2E")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    for i in range(10):
        ang = i * 36
        rad = math.radians(ang)
        sx = int(round(290 * math.cos(rad)))
        sy = int(round(290 * math.sin(rad)))
        parts.append(s3d.at(s3d.material(s3d.box(f"fire_ring_stone_{i}", 130, 96, 90), *ROCK), x=sx, y=sy, z=0, rz=ang))

    embers = s3d.at(s3d.material(s3d.cylinder("ember_bed", 520, 36), *LIGHT), z=6)
    log_a = s3d.at(s3d.material(s3d.box("charred_log_a", 360, 64, 56), *BARK), z=36, rz=35)
    log_b = s3d.at(s3d.material(s3d.box("charred_log_b", 360, 64, 56), *BARK), z=44, rz=-40)
    parts.extend([embers, log_a, log_b])

    leg_specs = [
        (200, 0, 0, -13),
        (-200, 6, 0, 13),
        (6, 200, 13, 0),
    ]
    for i, (lx, ly, rx_deg, ry_deg) in enumerate(leg_specs):
        parts.append(s3d.at(s3d.material(s3d.box(f"tripod_leg_{i}", 32, 32, 1000), *STEEL), x=lx, y=ly, z=0, rx=rx_deg, ry=ry_deg))

    with s3d.facets(12):
        apex_ring = s3d.at(s3d.material(s3d.cylinder("tripod_apex_ring", 140, 36), *STEEL), z=900)
        chain_rod = s3d.at(s3d.material(s3d.cylinder("kettle_hang_rod", 18, 280), *STEEL), z=625)
        kettle_outer = s3d.at(s3d.material(s3d.cylinder("melon_kettle_body", 260, 200), *RIND_DARK), z=420)
        kettle_cut = s3d.at(s3d.cylinder("kettle_interior_cut", 220, 160), z=460)
        kettle = s3d.cut(kettle_outer, kettle_cut)
        lid = s3d.at(s3d.material(s3d.cone("kettle_lid", 240, 56, d2=80), *RIND_DARK), z=620)
        knob = s3d.at(s3d.material(s3d.cylinder("kettle_lid_knob", 44, 34), *BRASS), z=676)
        parts.extend([apex_ring, chain_rod, kettle, lid, knob])

    return s3d.assembly("wml_campfire_kettle", *parts)
