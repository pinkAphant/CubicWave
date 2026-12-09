"""Stylized low-poly graduation gear diploma scroll stand seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
VELVET = ("velvet", "#6B141C")
PAPER = ("fabric", "#F4EFE2")
RIBBON = ("fabric", "#B82028")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Walnut cradle base seated at z=0
    base = s3d.at(s3d.material(s3d.box("cradle_base", 460, 280, 24), *WALNUT), z=0)
    parts.append(base)

    # Velvet-lined cradle cheeks
    for side, sx in [("left", -210), ("right", 210)]:
        cheek = s3d.at(s3d.material(s3d.box(f"cradle_cheek_{side}", 40, 280, 110), *WALNUT), x=sx, z=24)
        liner = s3d.at(s3d.material(s3d.box(f"velvet_liner_{side}", 32, 260, 16), *VELVET), x=sx, z=134)
        parts.extend([cheek, liner])

    # Rolled diploma scroll lying across cradle at z=24..124
    with s3d.facets(12):
        scroll = s3d.at(
            s3d.material(s3d.cylinder("diploma_scroll", 100, 420), *PAPER),
            x=-210, z=74, ry=90,
        )
        ribbon = s3d.at(
            s3d.material(s3d.cylinder("satin_ribbon_band", 108, 36), *RIBBON),
            x=-18, z=74, ry=90,
        )
        parts.extend([scroll, ribbon])

    # Brass seal medallion on ribbon
    seal = s3d.at(s3d.material(s3d.box("brass_seal", 24, 24, 24), *BRASS), x=0, y=-54, z=62)
    parts.append(seal)

    return s3d.assembly("ev_graduation_gear_diploma_scroll_stand", *parts)
