"""Lacquered brass alto saxophone on tripod bell-cradle stand (260x240x680 mm)."""
import sand3d as s3d

BRASS = ("brass", "#E0B43E")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    with s3d.facets(8):
        # Tripod stand seated at z=0
        for i, (lx, ly) in enumerate(((0, -110), (-95, 55), (95, 55))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stand_leg_{i}", 16, 240), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_hub", 44, 60), *STEEL), z=200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_post", 24, 220), *STEEL), z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_cradle", 110, 24), *STEEL), z=470))
        # Flared bell + curved bow
        parts.append(s3d.at(s3d.material(s3d.cone("sax_bell", 48, 150, d2=150), *BRASS), z=494))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sax_bow", 48, 120), *BRASS), x=0, z=644))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sax_body", 42, 340), *BRASS), x=0, z=304))
        # S-neck + mouthpiece
        parts.append(s3d.at(s3d.material(s3d.cylinder("s_neck", 24, 110), *BRASS), x=0, y=-20, z=644, rx=60))
        parts.append(s3d.at(s3d.material(s3d.cone("mouthpiece", 24, 60, d2=14), *RUBBER), x=0, y=-70, z=700, rx=60))
        # Key-cup clusters
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"key_cup_{i}", 26, 14), *BRASS), x=-24, y=0, z=360 + i * 60, ry=90))
    return s3d.assembly("hobby_alto_saxophone_stand", *parts)
