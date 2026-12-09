"""Wheeled carnival confetti-blaster cannon cart with twin chrome air barrels."""
import sand3d as s3d

MAGENTA = ("painted_metal", "#E0287A")
CHROME = ("chrome", "#CFD6DC")
DARK = ("painted_metal", "#22262C")
TANK = ("painted_metal", "#2E86AB")

WHEEL_D = 240
WHEEL_W = 48


def build():
    parts = []
    # 4 chunky carnival wheels seated at z=0
    with s3d.facets(10):
        for i, (wx, wy) in enumerate(((-320, -220), (320, -220), (-320, 220), (320, 220))):
            wh = s3d.at(s3d.cylinder(f"cannon_wheel_{i}", WHEEL_D, WHEEL_W), rx=90, x=wx, y=wy + WHEEL_W // 2, z=WHEEL_D // 2)
            parts.append(s3d.material(wh, *DARK))

    # Magenta cart chassis & side skirts (780 x 640 x 420 at z=120..540)
    chassis = s3d.at(s3d.box("cannon_chassis", 780, 640, 420), z=120)
    parts.append(s3d.material(chassis, *MAGENTA))

    # Twin angled chrome air-cannon barrels pointing +Y and +Z
    with s3d.facets(8):
        for i, bx in enumerate((-140, 140)):
            barrel = s3d.at(s3d.cylinder(f"air_cannon_barrel_{i}", 110, 760), rx=68, x=bx, y=-180, z=520)
            parts.append(s3d.material(barrel, *CHROME))
            # Rear CO2 tank mounted behind barrels
            tank = s3d.at(s3d.cylinder(f"co2_tank_{i}", 120, 320), x=bx, y=-240, z=540)
            parts.append(s3d.material(tank, *TANK))

    return s3d.assembly("wf_carnival_rio_confetti_cannon", *parts)
