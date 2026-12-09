"""Compact brass and copper hot-nut roasting wagon with hoppers and casters."""
import sand3d as s3d

COPPER = ("copper", "#b86b3a")
BRASS = ("brass", "#d8ae42")
RUBBER = ("rubber", "#1e2022")
STEEL = ("brushed_steel", "#aeb5bc")


def build():
    parts = []
    with s3d.facets(12):
        for i, (x, y) in enumerate(((-430, -300), (430, -300), (-430, 300), (430, 300))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rubber_caster_{i}", 180, 70), *RUBBER), x=x, y=y, z=90, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("copper_cart_body", 1020, 620, 620), *COPPER), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("brass_countertop", 1100, 700, 70), *BRASS), z=800))
    parts.append(s3d.at(s3d.material(s3d.box("warming_hopper_left", 260, 300, 260), *BRASS), x=-260, z=870))
    parts.append(s3d.at(s3d.material(s3d.box("warming_hopper_right", 260, 300, 260), *BRASS), x=260, z=870))
    parts.append(s3d.at(s3d.material(s3d.box("scoop_holder", 180, 100, 120), *STEEL), x=0, y=-360, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("handle_left", 40, 220, 40), *BRASS), x=-570, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("handle_right", 40, 220, 40), *BRASS), x=570, z=760))
    return s3d.assembly("ev_popcorn_wagon_brass_hot_nut_cart", *parts)
