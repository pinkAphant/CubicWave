"""Folding hydraulic-style pet grooming table with overhead restraint arm."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
RUBBER = ("rubber", "#38A3A5")
CHROME = ("chrome", "#DCE2E8")

WIDTH = 920
DEPTH = 610
HEIGHT = 1420


def build():
    parts = []
    # Folding steel legs seated at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"table_leg_{sx}_{sy}", 44, 44, 820), *STEEL),
                x=sx * (WIDTH // 2 - 60),
                y=sy * (DEPTH // 2 - 60),
                z=0,
            )
            parts.append(leg)

    # Cross braces
    brace_f = s3d.at(s3d.material(s3d.box("cross_brace_f", WIDTH - 120, 28, 28), *STEEL), y=-(DEPTH // 2 - 60), z=240)
    brace_b = s3d.at(s3d.material(s3d.box("cross_brace_b", WIDTH - 120, 28, 28), *STEEL), y=DEPTH // 2 - 60, z=240)
    parts.extend([brace_f, brace_b])

    # Pebbled rubber tabletop
    top = s3d.at(s3d.material(s3d.box("grooming_tabletop", WIDTH, DEPTH, 48), *RUBBER), z=820)
    parts.append(top)

    # Overhead L-arm post + boom + restraint loop
    post = s3d.at(s3d.material(s3d.box("arm_post", 44, 44, 560), *CHROME), x=WIDTH // 2 - 80, z=868)
    boom = s3d.at(s3d.material(s3d.box("arm_boom", 420, 40, 40), *CHROME), x=WIDTH // 2 - 280, z=1380)
    parts.extend([post, boom])

    with s3d.facets(8):
        loop = s3d.at(s3d.material(s3d.torus("restraint_loop", 120, 16), *CHROME), x=WIDTH // 2 - 480, z=1310)
        parts.append(loop)

    return s3d.assembly("pet_grooming_table_fold_arm", *parts)
