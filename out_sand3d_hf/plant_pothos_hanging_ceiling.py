"""Hanging trailing Pothos vine in suspended ceramic bowl."""
import math
import sand3d as s3d

BRASS = ("brass", "#CCA03D")
CORD = ("fabric", "#DFD5C3")
POT = ("ceramic", "#EFEAE0")
SOIL = ("soil", "#3E2B1E")
LEAF_A = ("leaf", "#478C3E")
LEAF_B = ("leaf", "#73AB4B")


def build():
    parts = []

    # Brass ceiling hook ring at top z=1080
    with s3d.facets(8):
        hook_ring = s3d.at(
            s3d.material(s3d.torus("brass_ceiling_hook", 44, 14), *BRASS),
            x=0,
            y=0,
            z=1058,
            rx=90,
        )
        parts.append(hook_ring)

    # Four taut braided suspension cords descending to pot
    with s3d.facets(6):
        for i, deg in enumerate((45, 135, 225, 315)):
            rad = math.radians(deg)
            px = round(106 * math.cos(rad))
            py = round(106 * math.sin(rad))
            cord = s3d.material(
                s3d.loft(
                    f"macrame_cord_{i}",
                    s3d.at(s3d.circle(12), x=0, y=0, z=1032 + i * 4),
                    s3d.at(s3d.circle(12), x=px, y=py, z=580),
                ),
                *CORD,
            )
            parts.append(cord)

    # Rounded cream ceramic pot (z=460..640) + soil
    with s3d.facets(12):
        pot = s3d.material(
            s3d.loft(
                "ceramic_hanging_pot",
                s3d.at(s3d.circle(136), z=460),
                s3d.at(s3d.circle(220), z=555),
                s3d.at(s3d.circle(204), z=640),
            ),
            *POT,
        )
        soil = s3d.at(
            s3d.material(s3d.cylinder("pot_soil", 188, 22), *SOIL),
            z=612,
        )
        parts.extend([pot, soil])

    # Dense leafy crown + 6 trailing vine stems cascading down to z=0
    with s3d.facets(4):
        for i, deg in enumerate((0, 90, 180, 270, 45, 225)):
            rad = math.radians(deg)
            ox = round((167 if i < 4 else 140) * math.cos(rad))
            oy = round((167 if i < 4 else 140) * math.sin(rad))
            end_z = 0 if i % 2 == 0 else 140

            stem = s3d.material(
                s3d.loft(
                    f"trailing_vine_stem_{i}",
                    s3d.at(s3d.circle(14), x=round(60 * math.cos(rad)), y=round(60 * math.sin(rad)), z=626),
                    s3d.at(s3d.circle(12), x=ox, y=oy, z=644),
                    s3d.at(s3d.circle(10), x=ox, y=oy, z=end_z + 10),
                ),
                *LEAF_A,
            )
            parts.append(stem)

            for step_z in range(end_z + 20, 560, 140):
                leaf = s3d.at(
                    s3d.material(
                        s3d.box(f"pothos_leaf_{i}_{step_z}", 46, 36, 12),
                        *(LEAF_B if (step_z // 140 + i) % 2 == 0 else LEAF_A),
                    ),
                    x=ox,
                    y=oy,
                    z=step_z,
                    rz=deg,
                )
                parts.append(leaf)

    return s3d.assembly("plant_pothos_hanging_ceiling", *parts)
