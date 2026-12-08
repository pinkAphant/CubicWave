"""Nitrogen bottle and impact-gun pit cart with twin cylinders and regulator."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
GREEN = ("painted_metal", "#386E42")
ALU = ("aluminium", "#C4CCD2")
BLACK = ("rubber", "#1E2024")

W, D, H = 640, 580, 1340


def build():
    parts = []
    # 4 caster wheels at z=0..120
    with s3d.facets(8):
        for wx in (-260, 260):
            for wy in (-230, 230):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 120, 48), *BLACK), x=wx - 24, y=wy, z=60, ry=90))

    # Red dolly base frame at z=120..180
    parts.append(s3d.at(s3d.material(s3d.box("dolly_base", 640, 580, 60), *RED), z=120))

    # Twin green N2 cylinders at z=180..1220
    with s3d.facets(12):
        for cx in (-160, 160):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"n2_cyl_{cx}", 220, 1040), *GREEN), x=cx, y=80, z=180))
            parts.append(s3d.at(s3d.material(s3d.cone(f"n2_top_{cx}", 220, 120, d2=60), *GREEN), x=cx, y=80, z=1220))

    # Regulator manifold block + gauge at z=180..420
    parts.append(s3d.at(s3d.material(s3d.box("regulator_manifold", 240, 120, 160), *ALU), y=-120, z=220))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pressure_gauge", 90, 40), *ALU), y=-180, z=300, rx=90))

    # Aluminium impact gun resting on top at z=1220..1340
    parts.append(s3d.at(s3d.material(s3d.box("impact_gun_body", 240, 110, 120), *ALU), x=0, y=-120, z=1220))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("impact_socket", 70, 100), *ALU), x=120, y=-120, z=1280, ry=90))

    return s3d.assembly("pit_lane_nitrogen_wheelgun_cart", *parts)
