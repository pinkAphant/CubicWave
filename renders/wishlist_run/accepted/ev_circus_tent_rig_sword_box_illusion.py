"""Stylized low-poly magician's sword-box illusion rig (920x920x1650mm)."""
import sand3d as s3d

BOX_MAT = ("painted_metal", "#682478")
TRIM_MAT = ("painted_metal", "#E8C14C")
STEEL = ("steel", "#D0D6DE")
DARK = ("painted_metal", "#22242A")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-340, 340):
            for sy in (-340, 340):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 70, 60), *DARK), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("magician_box", 760, 760, 520), *BOX_MAT), z=60))
        parts.append(s3d.at(s3d.material(s3d.box("gold_trim", 780, 780, 40), *TRIM_MAT), z=540))
        parts.append(s3d.at(s3d.material(s3d.box("lid_open", 760, 60, 420), *BOX_MAT), y=350, z=580, rx=-18))
        # 8 angled stage swords piercing the box
        for i in range(8):
            import math
            ang = i * (2 * math.pi / 8)
            sx = int(round(180 * math.cos(ang)))
            sy = int(round(180 * math.sin(ang)))
            parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 24, 24, 1050), *STEEL), x=sx, y=sy, z=580, rx=12 if i % 2 == 0 else -12, ry=12 if i % 2 == 0 else -12))
    return s3d.assembly("ev_circus_tent_rig_sword_box_illusion", *parts)
