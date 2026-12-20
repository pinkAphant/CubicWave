"""Freestanding summer pergola with five alternating ribbed paper lanterns."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
LANTERN_COLORS = ("#FF4848", "#FFF4DC", "#4888FF", "#FF4848", "#FFF4DC")


def build():
    parts = []
    for side, x in (("left", -990), ("right", 990)):
        parts.append(s3d.material(s3d.at(s3d.box(f"timber_post_{side}", 120, 120, 2130), x=x, z=0), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("oak_crossbeam", 2100, 120, 120), z=2130), *OAK))
    with s3d.facets(10):
        for i, color in enumerate(LANTERN_COLORS):
            x = -760 + i * 380
            cord = s3d.material(s3d.at(s3d.cylinder(f"lantern_cord_{i}", 16, 280), x=x, z=1850), *OAK)
            lantern = s3d.material(s3d.at(s3d.sphere(f"paper_lantern_{i}", 210), x=x, z=1640), "light", color)
            parts.extend((cord, lantern))
    return s3d.assembly("sd_patio_string_pole_paper_lantern_pergola", *parts)
