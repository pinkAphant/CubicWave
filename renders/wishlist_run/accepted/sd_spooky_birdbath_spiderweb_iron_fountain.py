"""Wrought-iron spiderweb garden fountain with scalloped basin and brass spider spout."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
BASIN = ("painted_metal", "#2D3138")
BRASS = ("brass", "#B88A38")


def build():
    parts = []
    with s3d.facets(8):
        # 3-legged wrought-iron tripod pedestal (z=0..680)
        for i, (lx, ly) in enumerate(((0, -220), (-190, 110), (190, 110))):
            foot = s3d.at(s3d.material(s3d.cylinder(f"tripod_foot_{i}", 64, 24), *STEEL), x=lx, y=ly, z=0)
            leg = s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 36, 660), *STEEL), x=lx, y=ly, z=20)
            parts.extend([foot, leg])

        pedestal_collar = s3d.at(s3d.material(s3d.cylinder("pedestal_collar", 140, 48), *STEEL), z=640)
        parts.append(pedestal_collar)

        # Wide scalloped basin (z=680..820)
        basin_outer = s3d.at(s3d.material(s3d.cylinder("basin_outer", 640, 140), *BASIN), z=680)
        basin_cut = s3d.at(s3d.cylinder("basin_cut", 560, 120), z=710)
        basin = s3d.cut(basin_outer, basin_cut)
        parts.append(basin)

        # Central brass spider spout (z=820..1120)
        spout_stem = s3d.at(s3d.material(s3d.cylinder("spider_spout_stem", 48, 180), *BRASS), z=820)
        spider_body = s3d.at(s3d.material(s3d.sphere("spider_body", 110), *BRASS), z=960)
        spider_head = s3d.at(s3d.material(s3d.sphere("spider_head", 64), *BRASS), y=-64, z=990)
        parts.extend([spout_stem, spider_body, spider_head])

        # 8 brass spider legs reaching down to basin rim
        for i in range(8):
            import math
            ang = math.radians(i * 45)
            lx = int(round(110 * math.cos(ang)))
            ly = int(round(110 * math.sin(ang)))
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"spider_leg_{i}", 16, 160), *BRASS),
                x=lx, y=ly, z=820,
            )
            parts.append(leg)

    return s3d.assembly("sd_spooky_birdbath_spiderweb_iron_fountain", *parts)
