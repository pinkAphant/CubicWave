"""1000-lb rotating engine assembly stand seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#C82824")
STEEL = ("steel", "#383C42")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    # 4 swivel casters at z=0..60
    with s3d.facets(8):
        for sx in (-320, 320):
            for sy in (-320, 320):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 60, 40), *RUBBER), x=sx, y=sy, z=0))
                parts.append(s3d.at(s3d.material(s3d.box(f"caster_fork_{sx}_{sy}", 44, 44, 30), *STEEL), x=sx, y=sy, z=40))

    # T-base crossbeams at z=70..110
    parts.append(s3d.at(s3d.material(s3d.box("base_beam_x", 820, 64, 40), *RED), y=-320, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("base_beam_y", 64, 940, 40), *RED), x=-320, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("base_beam_y2", 64, 940, 40), *RED), x=320, z=70))

    # Center hub + angled upright post (z=110..820)
    parts.append(s3d.at(s3d.material(s3d.box("post_base_plate", 220, 220, 30), *RED), z=110))
    parts.append(s3d.at(s3d.material(s3d.box("upright_post", 90, 90, 680), *RED), z=140))

    # Rotating 4-arm mounting head at z=820..920
    head_collar = s3d.at(s3d.material(s3d.box("head_collar", 140, 140, 40), *STEEL), z=820)
    arm_x = s3d.at(s3d.material(s3d.box("head_arm_x", 680, 48, 36), *STEEL), z=840)
    arm_y = s3d.at(s3d.material(s3d.box("head_arm_y", 48, 680, 36), *STEEL), z=840)
    head_group = s3d.group("rotating_head_group", head_collar, arm_x, arm_y)
    s3d.joint("head_rotate", head_group, on=s3d.bbox(parts[5], "+Z"), kind="revolute", axis="Z", range=(0, 360))
    parts.append(head_group)

    return s3d.assembly("shop_rotating_engine_stand", *parts)
