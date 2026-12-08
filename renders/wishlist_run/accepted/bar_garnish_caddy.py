"""Brushed steel 6-compartment bar garnish caddy with hinged glass lid."""
import sand3d as s3d

STEEL = ("steel", "#454A52")
GLASS = ("glass", "#D4EEF4")
LIME = ("leaf", "#4CAF50")
CHERRY = ("glossy_plastic", "#C62828")
OLIVE = ("leaf", "#7CB342")


def build():
    parts = []
    # Brushed steel base tray (460 x 152 x 48 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("caddy_base", 460, 152, 48), *STEEL), z=0))

    # 6 compartment dividers (3 along X, 2 along Y)
    for dx in (-76, 76):
        parts.append(s3d.at(s3d.material(s3d.box(f"div_x_{dx}", 10, 140, 24), *STEEL), x=dx, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("div_y", 440, 10, 24), *STEEL), y=0, z=48))

    # Lime, cherry, and olive garnish trays seated inside compartments at z=48
    with s3d.facets(6):
        for i, (cx, mat) in enumerate(((-152, LIME), (0, CHERRY), (152, OLIVE))):
            for j, cy in enumerate((-38, 38)):
                parts.append(s3d.at(s3d.material(s3d.sphere(f"garnish_{i}_{j}", 36), *mat), x=cx, y=cy, z=48))

    # Hinged glass sneeze lid at z=48..94
    lid_frame = s3d.at(s3d.material(s3d.box("sneeze_lid_frame", 460, 152, 10), *STEEL), z=84)
    lid_glass = s3d.at(s3d.material(s3d.box("sneeze_lid_glass", 440, 132, 10), *GLASS), z=74)
    parts.extend([lid_frame, lid_glass])

    return s3d.assembly("bar_garnish_caddy", *parts)
