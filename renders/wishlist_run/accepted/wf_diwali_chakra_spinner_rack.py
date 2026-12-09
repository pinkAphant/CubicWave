"""Festive Diwali chakra ground spinner and anar fountain display rack."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
RED = ("painted_metal", "#C9342C")
GOLD = ("brass", "#E0B43E")
GREEN = ("painted_metal", "#2E7D4F")
BLUE = ("painted_metal", "#2B5282")
ORANGE = ("painted_metal", "#E06D28")


def build():
    parts = []
    # Stepped pine vendor tray (560 x 340 x 48 at z=0)
    tray_base = s3d.at(s3d.material(s3d.box("tray_base", 560, 340, 24), *PINE), z=0)
    tray_rim_f = s3d.at(s3d.material(s3d.box("tray_rim_f", 560, 24, 24), *PINE), y=-158, z=24)
    tray_rim_b = s3d.at(s3d.material(s3d.box("tray_rim_b", 560, 24, 24), *PINE), y=158, z=24)
    tray_rim_l = s3d.at(s3d.material(s3d.box("tray_rim_l", 24, 292, 24), *PINE), x=-268, z=24)
    tray_rim_r = s3d.at(s3d.material(s3d.box("tray_rim_r", 24, 292, 24), *PINE), x=268, z=24)
    parts.extend([tray_base, tray_rim_f, tray_rim_b, tray_rim_l, tray_rim_r])

    # Colorful coiled paper chakra wheels seated on tray (z=48)
    with s3d.facets(8):
        for idx, (cx, cy, mat) in enumerate([
            (-180, -60, RED),
            (-180, 60, GOLD),
            (-60, -60, GREEN),
            (-60, 60, BLUE),
            (60, -60, ORANGE),
            (60, 60, RED),
        ]):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"chakra_wheel_{idx}", 96, 18), *mat), x=cx, y=cy, z=48)
            parts.append(wheel)

    # Conical anar firework fountains on right side (z=48..320)
    with s3d.facets(8):
        for idx, (fx, fy, mat) in enumerate([
            (160, -70, GOLD),
            (220, 0, ORANGE),
            (160, 70, RED),
        ]):
            cone = s3d.at(s3d.material(s3d.cone(f"anar_fountain_{idx}", 76, 272, d2=24), *mat), x=fx, y=fy, z=48)
            parts.append(cone)

    return s3d.assembly("wf_diwali_chakra_spinner_rack", *parts)
