"""Raised 1500-radius quarter pipe with vertical extension and stepped cheeks."""
import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 3000, 3000, 2100
CONCRETE = ("concrete", "#d6d2c6")
CHROME = ("chrome", "#c8d0d8")


def _profile(name, yz, thickness):
    return s3d.extrude(name, s3d.poly([(-z, y) for y, z in yz]), thickness)


def build():
    curve = []
    for i in range(17):
        a = math.radians(90 * i / 16)
        curve.append((-1500 + round(1500 * math.sin(a)), 1500 - round(1500 * math.cos(a))))
    riding_yz = [(-1500, 0), (1500, 0), (1500, 1900), (0, 1900), (0, 2070), (0, 1500)]
    riding_yz += list(reversed(curve[:-1]))
    parts = [s3d.material(s3d.at(
        _profile("sixteen_segment_vert_transition", riding_yz, 2600), ry=90, x=-1300), *CONCRETE)]

    for tag, x in (("left", -1500), ("right", 1300)):
        cheek_yz = [(-1500, 0), (1500, 0), (1500, 1500), (300, 2070),
                    (0, 2070), (0, 1500)] + list(reversed(curve[:-1]))
        cheek = _profile(f"{tag}_chamfered_step_down_cheek", cheek_yz, 200)
        parts.append(s3d.material(s3d.at(s3d.chamfer(cheek, 40), ry=90, x=x), *CONCRETE))

    parts.append(s3d.material(s3d.at(
        s3d.box("elevated_extension_deck", 2600, 1450, 170), y=725, z=1900), *CONCRETE))
    with s3d.facets(12):
        parts.append(s3d.material(s3d.at(
            s3d.cylinder("elevated_sixty_mm_chrome_coping", 60, 2960), ry=90,
            x=-1480, y=0, z=2070), *CHROME))
    return s3d.assembly("c12_skate_vert_extension_3x3", *parts)
