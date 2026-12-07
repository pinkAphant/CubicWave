"""Roof-penetrating rambler chimney with z-stacked step flashing and rain cap."""
import sand3d as s3d

STEEL = ("brushed_steel", "#9ea5ac")
TERRA = ("ceramic", "#9b4938")
CLAY = ("ceramic", "#a66248")
CONCRETE = ("concrete", "#b5b1a7")
DARK = ("steel", "#383d42")
CAP = ("painted_metal", "#33383e")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    parts = []
    for i, (w, z) in enumerate(((1200, 0), (1100, 50), (1000, 100))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"step_flashing_{i}", w, w, 50), z=z), *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("chimney_stack", 960, 960, 1300), z=150), *TERRA))
    cap = s3d.material(
        s3d.at(s3d.box("cap_slab", 1080, 1080, 80), z=1450), *CONCRETE)
    parts.append(s3d.chamfer(cap, 20))
    for i, cx in enumerate((-240, 240)):
        with s3d.facets(16):
            flue = s3d.at(s3d.cylinder(f"flue_liner_{i}", 300, 120), x=cx, z=1530)
        parts.append(s3d.material(flue, *CLAY))
    for i, (px, py) in enumerate(((-340, -340), (-340, 340), (340, -340), (340, 340))):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"cap_post_{i}", 40, 40, 170), x=px, y=py, z=1530), *DARK))
    with s3d.facets(4):
        roof = s3d.at(s3d.cone("rain_cap", 1100, 100), rz=45, z=1700)
    parts.append(s3d.material(roof, *CAP))
    return s3d.assembly("rambler_chimney_roof_cap_1200", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/rambler_chimney_roof_cap_1200.glb")
