"""scrap_fort_spike_palisade — 2000x480x2200 mm timber-and-rebar spike palisade.

Horizontal railroad-tie sill, five 140x140 timber posts, corrugated rusted steel
cladding, and outward-angled sharpened rebar stakes protruding at 45 degrees.
"""
import sand3d as s3d

PINE = ("pine", "#7d6042")
RUST = ("steel", "#6d4128")
REBAR = ("steel", "#45494e")


def build():
    parts = []
    with s3d.facets(8):
        sill = s3d.at(s3d.material(s3d.box("tie_sill", 2000, 480, 120), *PINE), z=0)
        parts.append(sill)
        for i in range(5):
            x = -800 + i * 400
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{i}", 140, 140, 2080), *PINE), x=x, z=120))
            parts.append(s3d.at(s3d.material(s3d.cone(f"stake_{i}", 40, 320, d2=8), *REBAR),
                                x=x, y=-120, z=1900, rx=45))
        for i in range(4):
            x = -600 + i * 400
            parts.append(s3d.at(s3d.material(s3d.box(f"clad_{i}", 400, 24, 1900), *RUST), x=x, y=82, z=120))
    return s3d.assembly("scrap_fort_spike_palisade", *parts)
