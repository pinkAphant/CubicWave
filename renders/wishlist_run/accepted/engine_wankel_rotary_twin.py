"""Twin-rotor Wankel rotary engine with peanut housings and intake plenum."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
IRON = ("steel", "#383C42")
BLUE = ("painted_metal", "#2E5888")
DARK = ("steel", "#22252A")

WIDTH = 520
DEPTH = 560
HEIGHT = 620


def build():
    parts = []
    # Compact lower sump & iron mounting plates at z=0
    parts.append(s3d.at(s3d.material(s3d.box("engine_sump", 420, 480, 110), *IRON), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_iron_plate", 460, 520, 36), *IRON), z=110))
    parts.append(s3d.at(s3d.material(s3d.box("upper_iron_plate", 460, 520, 36), *IRON), z=260))

    # Twin peanut-shaped Wankel rotor housings (front and rear)
    with s3d.facets(12):
        for idx, hy in enumerate((-130, 130)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rotor_housing_{idx}", 240, 180), *ALU), x=-120, y=hy, z=146, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"eccentric_pulley_{idx}", 110, 44), *DARK), x=120, y=hy, z=146, ry=90))

    # Blue intake plenum spanning across the top (z=420..520)
    parts.append(s3d.at(s3d.material(s3d.box("intake_plenum", 220, 480, 100), *BLUE), x=110, z=420))
    # Top throttle body / airbox riser reaching z=620
    parts.append(s3d.at(s3d.material(s3d.box("throttle_body", 160, 180, 100), *BLUE), x=110, z=520))

    return s3d.assembly("engine_wankel_rotary_twin", *parts)
