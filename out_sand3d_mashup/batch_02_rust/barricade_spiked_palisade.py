"""Angled timber palisade assault barricade with rear brace struts 2020x1140x1620 mm."""
import sand3d as s3d

LOG = ("bark", "#6C5036")
TIP = ("pine", "#B48C5A")
BRACE = ("oak", "#845E3A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_sill", 2020, 260, 60), *BRACE), y=-220, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rear_sill", 2020, 200, 60), *BRACE), y=380, z=0))
    with s3d.facets(8):
        for lx in range(-850, 930, 240):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stake_{lx}", 210, 1280), *LOG), x=lx, y=-220, z=40, rx=-18))
            parts.append(s3d.at(s3d.material(s3d.cone(f"tip_{lx}", 210, 320, d2=18), *TIP), x=lx, y=-620, z=1240, rx=-18))
    parts.append(s3d.at(s3d.material(s3d.box("cross_beam", 2020, 120, 120), *BRACE), y=-120, z=640))
    for sx in (-680, 680):
        parts.append(s3d.at(s3d.material(s3d.box(f"rear_prop_{sx}", 110, 110, 940), *BRACE), x=sx, y=380, z=40, rx=34))
    return s3d.assembly("barricade_spiked_palisade", *parts)
