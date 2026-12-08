"""Carved stone temple fire bowl with fluted pedestal and roaring fire."""
import sand3d as s3d

ROCK = ("rock", "#787C82")
FIRE = ("light", "#FF6420")


def build():
    parts = []
    with s3d.facets(12):
        # Fluted stone pedestal (820 x 820 x 520)
        base = s3d.at(s3d.material(s3d.cylinder("pedestal_base", 820, 120), *ROCK), z=0)
        shaft = s3d.at(s3d.material(s3d.cylinder("pedestal_shaft", 420, 400), *ROCK), z=120)
        parts.extend([base, shaft])

        # Wide carved stone basin (z=520..760)
        basin_outer = s3d.at(s3d.material(s3d.cone("fire_basin", 420, 240, d2=820), *ROCK), z=520)
        basin_cut = s3d.at(s3d.cylinder("basin_cavity", 680, 180), z=600)
        basin = s3d.cut(basin_outer, basin_cut)
        parts.append(basin)

        # Roaring fire inside basin (z=600..1080)
        for i, (fx, fy, fd, fh) in enumerate([
            (0, 0, 420, 480),
            (-140, -80, 280, 340),
            (140, 80, 280, 360),
            (40, -140, 260, 320),
            (-60, 140, 260, 330),
        ]):
            flame = s3d.at(
                s3d.material(s3d.cone(f"fire_flame_{i}", fd, fh, d2=20), *FIRE),
                x=fx, y=fy, z=600,
            )
            parts.append(flame)

    return s3d.assembly("dungeon_light_stone_fire_bowl", *parts)
