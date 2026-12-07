"""kit_soup_can_single — chunky tin soup can with rolled chimes, pull-tab boss, and split label."""
import sand3d as s3d

STEEL = ("brushed_steel", "#CFD4DA")
RED = ("plastic", "#C9322B")
CREAM = ("plastic", "#F3EEE2")


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.at(s3d.cylinder("tin_can_body", 76, 100), z=0)
        parts.append(s3d.material(body, *STEEL))
        top = s3d.at(s3d.cylinder("top_rolled_chime", 79, 20), z=90)
        parts.append(s3d.material(top, *STEEL))
        label_low = s3d.at(s3d.cylinder("cream_lower_label", 77, 36), z=14)
        parts.append(s3d.material(label_low, *CREAM))
        label_top = s3d.at(s3d.cylinder("crimson_upper_label", 77, 36), z=52)
        parts.append(s3d.material(label_top, *RED))
    boss = s3d.at(s3d.box("pull_tab_boss", 20, 14, 8), z=106)
    parts.append(s3d.material(boss, *STEEL))
    return s3d.assembly("kit_soup_can_single", *parts)
