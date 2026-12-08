"""Faceted skull candy dispenser with glass brain dome and lever jaw."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 165, 185, 290
BONE = ("ceramic", "#e5e0d5")
GLASS = ("glass", "#e6f4f8")
CANDY = ("plastic", "#f97316")
DARK = ("plastic", "#181a1e")


def build():
    parts = []
    base = s3d.at(s3d.material(s3d.box("skull_dispenser_base", 165, 185, 20), *BONE), z=0)
    parts.append(base)
    with s3d.facets(8):
        cranium = s3d.loft("hollow_skull_cranium",
            s3d.at(s3d.polygon(8, 142), z=0),
            s3d.at(s3d.polygon(8, 158), z=55),
            s3d.at(s3d.polygon(8, 128), z=130))
        eye_l = s3d.at(s3d.cylinder("left_eye_socket_tool", 48, 70), x=-34, y=-62, z=82, rx=90)
        eye_r = s3d.at(s3d.cylinder("right_eye_socket_tool", 48, 70), x=34, y=-62, z=82, rx=90)
        cranium = s3d.at(s3d.material(s3d.cut(cranium, eye_l, eye_r), *BONE), z=55)
        parts.append(cranium)
        parts.append(s3d.at(s3d.material(s3d.cone("triangular_nasal_cavity", 28, 12, d2=8), *DARK), y=-76, z=86, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("orange_candy_fill", 116), *CANDY), z=157))
        for i, (x, y) in enumerate(((-30, -22), (28, -18), (0, 25))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"visible_candy_{i}", 34), *CANDY), x=x, y=y, z=230))
        parts.append(s3d.at(s3d.material(s3d.sphere("glass_brain_dome", 140), *GLASS), z=150))
    jaw = s3d.at(s3d.material(s3d.box("hinged_lower_jaw", 126, 102, 32), *BONE), y=-28, z=20)
    chute = s3d.at(s3d.material(s3d.box("jaw_candy_chute", 86, 50, 14), *BONE), y=-67, z=52)
    lever = s3d.at(s3d.material(s3d.box("jaw_pull_lever", 22, 18, 70), *DARK), y=-83, z=18)
    teeth = []
    for i, x in enumerate((-42, -14, 14, 42)):
        teeth.append(s3d.at(s3d.material(s3d.box(f"jaw_tooth_{i}", 20, 18, 28), *BONE), x=x, y=-75, z=66))
    jaw_group = s3d.group("jaw_pull_group", jaw, chute, lever, *teeth)
    s3d.joint("jaw_pull", jaw_group, on=s3d.bbox(base, "+Y+Z"), kind="revolute", axis="X", range=(0, 28))
    parts.append(jaw_group)
    return s3d.assembly("hallow_candy_dispenser_skull", *parts)
