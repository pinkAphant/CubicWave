"""Freestanding spring bunting pennant arch with twin pine poles and 9 pastel pennants."""
import sand3d as s3d

PINE = ("pine", "#F2EEE8")
CORD = ("fabric", "#EAE4DC")
PINK = ("fabric", "#F4A8C8")
BLUE = ("fabric", "#98D8F4")
YELLOW = ("fabric", "#F4E268")

WIDTH = 2200
POLE_H = 1950


def build():
    parts = []
    # Twin weighted pine pole stands at x = +/-1050 (spanning 2200 mm total width)
    for side, sx in [("left", -1050), ("right", 1050)]:
        base = s3d.at(s3d.material(s3d.box(f"pole_base_{side}", 100, 180, 40), *PINE), x=sx, z=0)
        pole = s3d.at(s3d.material(s3d.box(f"pole_{side}", 60, 60, POLE_H - 40), *PINE), x=sx, z=40)
        parts.extend([base, pole])

    # Drooping fabric cord spanning between poles at z = 1820
    cord = s3d.at(s3d.material(s3d.box("bunting_cord", 2100, 16, 16), *CORD), x=0, z=1820)
    parts.append(cord)

    # 9 alternating pastel pennants hanging from the cord
    for i in range(9):
        px = -880 + i * 220
        mat = [PINK, BLUE, YELLOW][i % 3]
        pennant = s3d.at(
            s3d.material(s3d.wedge(f"pennant_{i}", 120, 12, 160, top=0), *mat),
            x=px,
            z=1660,
        )
        parts.append(pennant)

    return s3d.assembly("sd_moss_stepping_stones_pastel_bunting_poles", *parts)
