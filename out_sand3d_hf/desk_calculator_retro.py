"""Chunky angled retro beige desktop calculator with display, solar bar, and keys."""
import sand3d as s3d

BEIGE = ("plastic", "#DCD5C4")
SAGE_GLASS = ("glass", "#566B58")
SOLAR = ("steel", "#2D3035")
CHARCOAL = ("rubber", "#34383E")
ORANGE = ("plastic", "#DF642A")


def build():
    # Total dims: 136 x 188 x 38 mm
    base = s3d.at(s3d.material(s3d.box("calc_base_chassis", 136, 188, 22), *BEIGE), z=0)
    hood = s3d.at(s3d.material(s3d.box("calc_display_hood", 136, 60, 16), *BEIGE), y=64, z=22)
    display = s3d.at(s3d.material(s3d.box("sage_display_strip", 76, 28, 10), *SAGE_GLASS), x=-20, y=64, z=30)
    solar = s3d.at(s3d.material(s3d.box("solar_cell_bar", 36, 20, 10), *SOLAR), x=42, y=64, z=30)
    parts = [base, hood, display, solar]

    # 3x3 charcoal digit keys + 2 orange clear/equals keys (all >= 10 mm thick)
    for r, ky in enumerate((10, -24, -58)):
        for c, kx in enumerate((-38, 0, 38)):
            parts.append(
                s3d.at(s3d.material(s3d.box(f"digit_key_{r}_{c}", 26, 22, 10), *CHARCOAL), x=kx, y=ky, z=20)
            )
    parts.append(s3d.at(s3d.material(s3d.box("clear_key", 26, 22, 10), *ORANGE), x=-38, y=-76, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("equals_key", 64, 22, 10), *ORANGE), x=19, y=-76, z=20))

    return s3d.assembly("desk_calculator_retro", *parts)
