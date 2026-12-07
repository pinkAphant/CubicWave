"""Double-rail brushed steel wall towel bar with draped bath towel 660x140x560mm, wall back +Y."""
import sand3d as s3d

STEEL = ("brushed_steel", "#A8B0B7")
FABRIC = ("fabric", "#4F7584")


def build():
    parts = []
    for sx in (-280, 280):
        plate = s3d.at(s3d.material(s3d.box(
            f"wall_plate_{sx}", 60, 10, 120), *STEEL), x=sx, y=60, z=436)
        arm_hi = s3d.at(s3d.material(s3d.box(
            f"standoff_hi_{sx}", 34, 85, 40), *STEEL), x=sx, y=12, z=490)
        arm_lo = s3d.at(s3d.material(s3d.box(
            f"standoff_lo_{sx}", 34, 85, 40), *STEEL), x=sx, y=12, z=430)
        parts += [plate, arm_hi, arm_lo]
    # twin parallel horizontal bars d=20 (front -Y at z=510, rear +Y at z=450)
    parts.append(s3d.material(s3d.wire(
        "front_bar", [(-330, -16, 510), (330, -16, 510)], 20), *STEEL))
    parts.append(s3d.material(s3d.wire(
        "rear_bar", [(-330, 24, 450), (330, 24, 450)], 20), *STEEL))

    # folded towel draped over the front bar
    towel_top = s3d.material(s3d.chamfer(s3d.at(s3d.box(
        "towel_top_fold", 460, 100, 56), y=16, z=504), 12), *FABRIC)
    towel_front = s3d.material(s3d.at(s3d.box(
        "towel_front_face", 460, 44, 530), y=-52, z=0), *FABRIC)
    towel_back = s3d.material(s3d.at(s3d.box(
        "towel_back_face", 420, 36, 96), y=46, z=460), *FABRIC)
    return s3d.assembly("towel_bar_double_with_towel", *parts, towel_top,
                        towel_front, towel_back)
