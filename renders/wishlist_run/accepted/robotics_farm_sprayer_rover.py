"""Autonomous agricultural sprayer rover with 60L tank, boom arms, and solar panel."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
TANK = ("plastic", "#DCD8CC")
ALU = ("aluminium", "#9EA4AA")
SOLAR = ("glass", "#1E324A")
RUBBER = ("rubber", "#222428")

WHEEL_D = 340
WHEEL_W = 90


def build():
    parts = []
    # Four high-clearance wheels seated at z=0
    with s3d.facets(12):
        for i, (wx, wy) in enumerate(((-320, -280), (320, -280), (-320, 280), (320, 280))):
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"rover_wheel_{i}", WHEEL_D, WHEEL_W), *RUBBER),
                x=wx - WHEEL_W // 2,
                y=wy,
                z=WHEEL_D // 2,
                ry=90,
            )
            parts.append(wheel)

    # Central steel chassis frame (z=180..260)
    chassis = s3d.at(s3d.material(s3d.box("rover_chassis", 640, 760, 80), *STEEL), z=180)
    parts.append(chassis)

    # Translucent 60L tank (z=260..620)
    tank = s3d.at(s3d.material(s3d.box("sprayer_tank", 420, 520, 360), *TANK), z=260)
    parts.append(tank)

    # Top glass solar panel (z=620..640)
    solar = s3d.at(s3d.material(s3d.box("solar_panel", 460, 560, 20), *SOLAR), z=620)
    parts.append(solar)

    # Folding aluminium spray boom arms (z=720..740, width 740 mm)
    boom_bar = s3d.at(s3d.material(s3d.box("spray_boom_bar", 740, 40, 20), *ALU), y=-220, z=720)
    boom_mast = s3d.at(s3d.material(s3d.box("spray_boom_mast", 40, 40, 100), *ALU), y=-220, z=620)
    parts.extend([boom_bar, boom_mast])

    return s3d.assembly("robotics_farm_sprayer_rover", *parts)
