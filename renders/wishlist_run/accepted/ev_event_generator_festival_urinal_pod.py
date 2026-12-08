"""4-bay cloverleaf open-air festival urinal kiosk with privacy fins and central vent stack."""
import sand3d as s3d

PLASTIC = ("plastic", "#3A7848")
STEEL = ("brushed_steel", "#B8C2CC")
CHROME = ("chrome", "#D8E0E8")
LIGHT = ("light", "#48E898")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pod_base", 1150, 120), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vent_stack", 260, 1920), *PLASTIC), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vent_cap", 340, 110), *STEEL), z=2040))
        parts.append(s3d.at(s3d.material(s3d.torus("status_ring", 300, 24), *LIGHT), z=1880))

    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"urinal_bay_{i}", 340, 260, 760), *PLASTIC), y=-360, z=120, rz=i * 90))
        parts.append(s3d.at(s3d.material(s3d.box(f"privacy_fin_{i}", 32, 320, 1120), *PLASTIC), x=-220 if i % 2 == 0 else 220, y=-220 if i < 2 else 220, z=120, rz=i * 90))

    return s3d.assembly("ev_event_generator_festival_urinal_pod", *parts)
