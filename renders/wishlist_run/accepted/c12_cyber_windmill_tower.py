"""Electric violet and chrome lattice wind turbine tower with 3-blade rotor."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
STEEL = ("steel", "#2D323A")
LIGHT = ("light", "#4CC9F0")

WIDTH = 1400
DEPTH = 1400
HEIGHT = 2400


def build():
    parts = []
    # 4 corner lattice legs at z=0..1720
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-220, -220), (220, -220), (-220, 220), (220, 220))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tower_leg_{i}", 48, 1720), *VIOLET), x=lx, y=ly, z=0))
        # 3 horizontal cross braces
        for b_idx, bz in enumerate((420, 920, 1420)):
            parts.append(s3d.at(s3d.material(s3d.box(f"brace_x_{b_idx}", 440, 36, 36), *CHROME), y=-220, z=bz))
            parts.append(s3d.at(s3d.material(s3d.box(f"brace_x2_{b_idx}", 440, 36, 36), *CHROME), y=220, z=bz))
            parts.append(s3d.at(s3d.material(s3d.box(f"brace_y_{b_idx}", 36, 440, 36), *CHROME), x=-220, z=bz))
            parts.append(s3d.at(s3d.material(s3d.box(f"brace_y2_{b_idx}", 36, 440, 36), *CHROME), x=220, z=bz))

    # Top generator nacelle (z=1720..1960) + glowing cyan status strip
    nacelle = s3d.at(s3d.material(s3d.box("generator_nacelle", 340, 520, 240), *VIOLET), y=60, z=1720)
    status = s3d.at(s3d.material(s3d.box("nacelle_status", 220, 24, 48), *LIGHT), y=-206, z=1820)
    parts.extend([nacelle, status])

    # 3-blade rotor hub centered at y=-280, z=1840 (spans y=-340..-220, z=1140..2400 -> 1400x1400x2400)
    with s3d.facets(8):
        hub = s3d.at(s3d.material(s3d.cylinder("rotor_hub", 140, 120), *CHROME), y=-220, z=1840, rx=90)
        parts.append(hub)

    for b_idx in range(3):
        ang = b_idx * 120
        blade = s3d.at(s3d.material(s3d.box(f"rotor_blade_{b_idx}", 110, 24, 620), *CHROME), y=-280, z=1840, ry=ang)
        parts.append(blade)

    return s3d.assembly("c12_cyber_windmill_tower", *parts)
