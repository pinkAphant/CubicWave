"""Low corrugated galvanized farmstead water cistern on timber cribbing with tap pipe (1950x1950x2350 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#989EA4")
PINE = ("pine", "#8A6B48")
BRASS = ("brass", "#B58D3C")


def build():
    parts = []
    # Cross-stacked timber cribbing base
    for sy in (-650, 0, 650):
        parts.append(s3d.at(s3d.material(s3d.box(f"crib_a_{sy}", 1850, 180, 180), *PINE), y=sy, z=0))
    for sx in (-650, 0, 650):
        parts.append(s3d.at(s3d.material(s3d.box(f"crib_b_{sx}", 180, 1850, 180), *PINE), x=sx, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("deck", 1920, 1920, 60), *PINE), z=360))
    with s3d.facets(22):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cistern", 1740, 1650), *GALV), z=420))
        for rz in range(560, 1960, 220):
            parts.append(s3d.at(s3d.material(s3d.torus(f"rib_{rz}", 1755, 24), *GALV), z=rz))
        parts.append(s3d.at(s3d.material(s3d.cone("lid", 1840, 280, d2=180), *GALV), z=2070))
        # Brass spigot tap pipe
        parts.append(s3d.at(s3d.material(s3d.cylinder("tap_pipe", 48, 260), *BRASS), y=-860, z=560, rx=90))
    asm = s3d.assembly("water_tower_corrugated_cistern", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
