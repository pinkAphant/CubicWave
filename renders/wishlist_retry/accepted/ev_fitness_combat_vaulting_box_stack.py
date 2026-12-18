"""1450x850x1180 mm stylized low-poly fitness combat (vaulting box stack) seated at z=0: 5-section tapered pine gymnastics vaulting horse crowned with a tufted leather top pad."""
import sand3d as s3d

PINE = ("pine", "#C4965A")
LEATHER = ("leather", "#7A4224")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-520, 520):
            for sy in (-260, 260):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"vault_foot_{sx}_{sy}", 64, 24), *RUBBER), x=sx, y=sy, z=0))
    # 5-section tapered pine vaulting horse body
    sections = [
        (24, 1450, 850),
        (320, 1380, 790),
        (620, 1260, 720),
        (900, 1080, 620),
        (1100, 860, 480),
    ]
    for i, (z0, w, d) in enumerate(sections):
        z1 = sections[i + 1][0] if i + 1 < len(sections) else 1120
        parts.append(s3d.at(s3d.material(s3d.box(f"vault_section_{i}", w, d, z1 - z0), *PINE), z=z0))
    # Tufted leather top pad seated flush on top section
    parts.append(s3d.at(s3d.material(s3d.box("leather_top_pad", 840, 460, 60), *LEATHER), z=1120))
    return s3d.assembly("ev_fitness_combat_vaulting_box_stack", *parts)
