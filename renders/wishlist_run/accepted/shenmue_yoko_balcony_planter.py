"""Second-story wooden balcony railing with flower boxes and bracketed deck."""
import sand3d as s3d

PLASTER = ("concrete", "#E6DCC8")
HINOKI = ("walnut", "#4A3222")
SOIL = ("soil", "#3E2B1E")
LEAF = ("leaf", "#3A7A38")
FLOWER = ("glossy_plastic", "#D84A6A")

WIDTH = 1800
DEPTH = 650
HEIGHT = 1050


def build():
    parts = []
    # Bracketed deck slab at z=0..120
    parts.append(s3d.at(s3d.material(s3d.box("balcony_deck", WIDTH, DEPTH, 120), *HINOKI), z=0))
    # Lower plaster parapet wall at z=120..560
    parts.append(s3d.at(s3d.material(s3d.box("parapet_wall", WIDTH, 140, 440), *PLASTER), y=-255, z=120))
    # Top wooden handrail at z=960..1050
    parts.append(s3d.at(s3d.material(s3d.box("handrail", WIDTH, 160, 90), *HINOKI), y=-255, z=960))
    # Vertical wooden balusters connecting parapet (z=560) to handrail (z=960)
    for bx in (-820, -410, 0, 410, 820):
        parts.append(s3d.at(s3d.material(s3d.box(f"baluster_{bx}", 60, 60, 400), *HINOKI), x=bx, y=-255, z=560))
    # Two flower boxes with soil and flowers
    for idx, fx in enumerate((-520, 520)):
        parts.append(s3d.at(s3d.material(s3d.box(f"flower_box_{idx}", 420, 220, 220), *HINOKI), x=fx, y=-110, z=560))
        parts.append(s3d.at(s3d.material(s3d.box(f"soil_{idx}", 380, 180, 40), *SOIL), x=fx, y=-110, z=780))
        for fidx, dx in enumerate((-110, 0, 110)):
            parts.append(s3d.at(s3d.material(s3d.box(f"leaf_{idx}_{fidx}", 80, 80, 90), *LEAF), x=fx + dx, y=-110, z=820))
            parts.append(s3d.at(s3d.material(s3d.box(f"flower_{idx}_{fidx}", 56, 56, 56), *FLOWER), x=fx + dx, y=-110, z=910))
    return s3d.assembly("shenmue_yoko_balcony_planter", *parts)
