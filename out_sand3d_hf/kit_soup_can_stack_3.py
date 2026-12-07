"""kit_soup_can_stack_3 — pantry pyramid of 3 labeled tin soup cans."""
import sand3d as s3d

STEEL = ("brushed_steel", "#CFD4DA")
TOMATO = ("plastic", "#C9322B")
EMERALD = ("plastic", "#2F7D4E")
MUSTARD = ("plastic", "#D9A32E")


def build():
    parts = []
    cans = [(-42, 0, TOMATO, "tomato"), (42, 0, EMERALD, "emerald"),
            (0, 110, MUSTARD, "mustard")]
    with s3d.facets(8):
        for cx, z0, (kind, hexcol), name in cans:
            body = s3d.at(s3d.cylinder(f"{name}_can_body", 80, 100), x=cx, z=z0)
            parts.append(s3d.material(body, *STEEL))
            top = s3d.at(s3d.cylinder(f"{name}_top_chime", 83, 20), x=cx, z=z0 + 90)
            parts.append(s3d.material(top, *STEEL))
            label = s3d.at(s3d.cylinder(f"{name}_label", 81, 60), x=cx, z=z0 + 18)
            parts.append(s3d.material(label, kind, hexcol))
    boss = s3d.at(s3d.box("mustard_pull_tab_boss", 20, 14, 8), z=216)
    parts.append(s3d.material(boss, *STEEL))
    return s3d.assembly("kit_soup_can_stack_3", *parts)
