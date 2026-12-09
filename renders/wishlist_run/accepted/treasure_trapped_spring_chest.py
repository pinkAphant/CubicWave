"""Trapped Spring-Dart Chest with tripwire hinge and dart-aperture plate (800x540x580 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#583822")
STEEL = ("steel", "#3C424A")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Four corner feet at z=0..40
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        parts.append(s3d.at(s3d.material(s3d.box(f"chest_foot_{i}", 70, 70, 40), *WALNUT), x=sx * 340, y=sy * 210, z=0))

    # Hollowed walnut chest body (z=40..420)
    body_outer = s3d.at(s3d.material(s3d.box("chest_body", 800, 540, 380), *WALNUT), z=40)
    body_cav = s3d.at(s3d.box("chest_cavity", 720, 460, 320), z=100)
    parts.append(s3d.cut(body_outer, body_cav))

    # Steel tripwire hinge bar across front
    parts.append(s3d.at(s3d.material(s3d.box("tripwire_hinge", 760, 24, 24), *STEEL), y=-276, z=390))

    # Front dart-aperture plate + brass false keyhole
    parts.append(s3d.at(s3d.material(s3d.box("dart_aperture_plate", 180, 16, 120), *STEEL), y=-274, z=220))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("false_keyhole", 44, 18), *BRASS), y=-272, z=260, rx=90))

    # Flat-top lid (z=420..460) + top brass lock plate (z=460..580)
    parts.append(s3d.at(s3d.material(s3d.box("chest_lid", 800, 540, 40), *WALNUT), z=420))
    parts.append(s3d.at(s3d.material(s3d.box("top_lock_plate", 120, 80, 120), *BRASS), y=-230, z=460))

    return s3d.assembly("treasure_trapped_spring_chest", *parts)
