"""Classic 4-leg galvanized steel Aermotor desert ranch windmill with 12-blade rotor and tail vane (1650x1850x4200 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#9AA0A6")
RUST = ("steel", "#7A4A2E")
RED_TIP = ("painted_metal", "#A83226")


def build():
    parts = []
    # 4 tapered angle-iron legs meeting near tower cap
    for sx, ry in ((-420, 6), (420, -6)):
        for sy, rx in ((-420, -6), (420, 6)):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 3550), *GALV), x=sx, y=sy, z=0, rx=rx, ry=ry))
    # Horizontal girth braces at 4 heights
    for hz, span in ((750, 760), (1550, 620), (2350, 480), (3150, 340)):
        parts.append(s3d.at(s3d.material(s3d.box(f"gf_{hz}", span, 28, 28), *RUST), y=-span // 2, z=hz))
        parts.append(s3d.at(s3d.material(s3d.box(f"gb_{hz}", span, 28, 28), *RUST), y=span // 2, z=hz))
        parts.append(s3d.at(s3d.material(s3d.box(f"gl_{hz}", 28, span, 28), *RUST), x=-span // 2, z=hz))
        parts.append(s3d.at(s3d.material(s3d.box(f"gr_{hz}", 28, span, 28), *RUST), x=span // 2, z=hz))
    # Central pump rod + gearbox head
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_rod", 32, 3520), *RUST), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hub", 150, 140), *RUST), y=-210, z=3620, rx=90))
        parts.append(s3d.at(s3d.material(s3d.torus("outer_rim", 1320, 26), *GALV), y=-270, z=3620, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("gearbox", 180, 320, 200), *RUST), z=3520))
    # 12 radial fan blades
    for i in range(12):
        ang = i * 30
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 115, 16, 560), *GALV), x=0, y=-275, z=3620, ry=ang))
    # Rear boom + red-tipped tail vane
    parts.append(s3d.at(s3d.material(s3d.box("tail_boom", 32, 1050, 32), *GALV), y=620, z=3610))
    parts.append(s3d.at(s3d.material(s3d.box("tail_vane", 18, 620, 480), *RED_TIP), y=1080, z=3390))
    asm = s3d.assembly("desert_windmill_aermotor_classic", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
