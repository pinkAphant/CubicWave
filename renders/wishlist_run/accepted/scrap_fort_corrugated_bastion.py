"""Double-wall gravel-filled corrugated gabion bastion (2200x620x2350 mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#8C9298")
ROD = ("steel", "#484C50")
ROCK = ("rock", "#7C7266")


def build():
    parts = []
    for wy in (-225, 225):
        parts.append(s3d.at(s3d.material(s3d.box(f"corrugated_wall_{wy}", 2200, 24, 2350), *STEEL), y=wy, z=0))
        for i in range(11):
            parts.append(s3d.at(s3d.material(s3d.box(f"corrugation_{wy}_{i}", 24, 24, 2350), *STEEL), x=-1000 + i * 200, y=wy, z=0))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"tie_rod_{i}", 20, 450, 20), *ROD), x=-900 + i * 360, z=200 + (i % 2) * 1900))
    with s3d.facets(8):
        for i in range(10):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"rubble_{i}", 220), *ROCK), x=-900 + i * 200, y=(i % 3 - 1) * 120, z=2230))
    return s3d.assembly("scrap_fort_corrugated_bastion", *parts)
