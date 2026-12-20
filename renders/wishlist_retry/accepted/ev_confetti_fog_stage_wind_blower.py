"""Stylized low-poly squirrel-cage theatrical wind machine on caster cradle."""
import sand3d as s3d

BLUE = ("painted_metal", "#2A5C9A")
STEEL = ("steel", "#C4CCD4")
DARK = ("painted_metal", "#23262C")
RUBBER = ("rubber", "#1C1E22")


def build():
    parts = []
    with s3d.facets(8):
        # 4 caster wheels at z=0
        for wx in (-280, 280):
            for wy in (-240, 240):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 64, 48), *RUBBER), x=wx, y=wy, z=0))

    # Base cradle frame at z=48..96
    parts.append(s3d.at(s3d.material(s3d.box("cradle_base", 640, 560, 48), *DARK), z=48))

    # Protective steel intake mesh cage (open lattice bars)
    for bx in range(-240, 241, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"mesh_f_{bx}", 16, 16, 520), *STEEL), x=bx, y=-260, z=96))
        parts.append(s3d.at(s3d.material(s3d.box(f"mesh_b_{bx}", 16, 16, 520), *STEEL), x=bx, y=260, z=96))
    for by in range(-200, 201, 100):
        parts.append(s3d.at(s3d.material(s3d.box(f"mesh_l_{by}", 16, 16, 520), *STEEL), x=-300, y=by, z=96))
        parts.append(s3d.at(s3d.material(s3d.box(f"mesh_r_{by}", 16, 16, 520), *STEEL), x=300, y=by, z=96))

    # Top ring & motor housing
    parts.append(s3d.at(s3d.material(s3d.box("top_ring", 620, 540, 32), *BLUE), z=616))
    parts.append(s3d.at(s3d.material(s3d.box("motor_pod", 220, 220, 180), *BLUE), z=648))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 24, 24, 120), *STEEL), x=-320, z=648))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 24, 24, 120), *STEEL), x=320, z=648))

    return s3d.assembly("ev_confetti_fog_stage_wind_blower", *parts)
