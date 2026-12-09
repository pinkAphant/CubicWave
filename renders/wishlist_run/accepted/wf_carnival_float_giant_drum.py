"""Colossal samba-drum parade float with tilted surdo drum and cymbal arches (2500x1200x2250 mm)."""
import sand3d as s3d

WHEEL = ("rubber", "#1E2025")
DRUM = ("painted_metal", "#24A148")
GOLD = ("brass", "#E0B43E")
TRIM = ("painted_metal", "#F4F6F8")


def build():
    parts = []
    # 4 chunky parade wheels at z=0
    with s3d.facets(12):
        for wx in (-920, 920):
            for wy in (-520, 520):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 340, 120), *WHEEL), x=wx, y=wy, z=170, rx=90))

    # Platform deck at z=340..460
    parts.append(s3d.at(s3d.material(s3d.box("float_deck", 2500, 1200, 120), *DRUM), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("deck_trim_f", 2520, 40, 60), *GOLD), y=-610, z=370))
    parts.append(s3d.at(s3d.material(s3d.box("deck_trim_b", 2520, 40, 60), *GOLD), y=610, z=370))

    # Giant tilted surdo drum (1500 mm dia)
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("surdo_drum", 1500, 920), *DRUM), x=-350, z=1150, ry=22))
        parts.append(s3d.at(s3d.material(s3d.cylinder("surdo_head", 1520, 60), *TRIM), x=-680, z=1150, ry=22))
        parts.append(s3d.at(s3d.material(s3d.cylinder("surdo_rim", 1540, 80), *GOLD), x=-20, z=1150, ry=22))

    # Twin cymbal arches on rear/side posts
    for cx in (650, 1050):
        parts.append(s3d.at(s3d.material(s3d.box(f"cym_post_{cx}", 80, 80, 1400), *GOLD), x=cx, y=350, z=460))
        with s3d.facets(12):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cymbal_{cx}", 480, 36), *GOLD), x=cx, y=350, z=1860))

    return s3d.assembly("wf_carnival_float_giant_drum", *parts)
