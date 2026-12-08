"""Stylized low-poly 5-section tapered pine gymnastics vaulting horse with leather top pad."""
import sand3d as s3d

PINE = ("pine", "#C4965A")
LEATHER = ("leather", "#7A4224")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    # 5-section tapered pine vaulting horse seated at z=0
    with s3d.facets(12):
        for sx in (-520, 520):
            for sy in (-240, 240):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"vault_foot_{sx}_{sy}", 64, 420), *PINE), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("vault_frame", 1320, 620, 80), *PINE), z=420))
        parts.append(s3d.at(s3d.material(s3d.box("vault_body", 1240, 560, 380), *PINE), z=500))
        parts.append(s3d.at(s3d.material(s3d.box("vault_pad", 1260, 580, 120), *LEATHER), z=880))
        parts.append(s3d.at(s3d.material(s3d.box("vault_neck", 220, 240, 220), *PINE), x=520, z=960))
        parts.append(s3d.at(s3d.material(s3d.box("vault_head", 260, 180, 160), *LEATHER), x=620, z=1020))
    return s3d.assembly("ev_fitness_combat_vaulting_box_stack", *parts)
