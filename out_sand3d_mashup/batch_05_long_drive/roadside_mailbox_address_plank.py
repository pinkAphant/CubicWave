"""Weathered desert route mailbox on timber post with horizontal address board and chain (560x510x1310 mm)."""
import sand3d as s3d

PINE = ("pine", "#886B49")
SIGN_WHT = ("painted_metal", "#CFC8B8")
RUST_BOX = ("steel", "#704228")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("post", 102, 102, 1080), *PINE))
    # Hanging horizontal address plank on side arm
    parts.append(s3d.at(s3d.material(s3d.box("side_arm", 460, 48, 48), *PINE), x=210, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("addr_board", 380, 28, 135), *SIGN_WHT), x=230, z=770))
    for cx in (110, 350):
        parts.append(s3d.at(s3d.material(s3d.box(f"chain_{cx}", 12, 12, 65), *RUST_BOX), x=cx, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("mb_base", 205, 500, 115), *RUST_BOX), z=1080))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mb_arch", 205, 500), *RUST_BOX), y=250, z=1195, rx=90))
    asm = s3d.assembly("roadside_mailbox_address_plank", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
