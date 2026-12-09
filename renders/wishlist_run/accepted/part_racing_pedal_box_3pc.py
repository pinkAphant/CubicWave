"""Floor-mount 3-pedal racing pedal box seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#2C3034")
ALU = ("aluminium", "#C8D0D6")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Steel cradle baseplate (340 x 280 x 16 at z=0..16)
    parts.append(s3d.at(s3d.material(s3d.box("cradle_baseplate", 340, 280, 16), *STEEL), z=0))
    # Side mounting cheeks
    for sx in (-158, 158):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_cheek_{sx}", 24, 260, 220), *STEEL), x=sx, z=16))
    # Rear mounting spine
    parts.append(s3d.at(s3d.material(s3d.box("cradle_spine", 316, 24, 240), *STEEL), y=128, z=16))

    # Three drilled aluminium pedal arms + rubber pads
    with s3d.facets(8):
        for idx, (px, ph) in enumerate(((-96, 190), (0, 170), (96, 150))):
            parts.append(s3d.at(s3d.material(s3d.box(f"pedal_arm_{idx}", 16, 16, ph), *ALU), x=px, y=40, z=16))
            parts.append(s3d.at(s3d.material(s3d.box(f"pedal_pad_{idx}", 64, 18, 76), *RUBBER), x=px, y=32, z=16 + ph - 20))

        # Dual balance-bar master cylinders mounted on rear spine
        for idx, mx in enumerate((-70, 70)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"master_cyl_{idx}", 44, 140), *ALU), x=mx, y=104, z=180, rx=90))

    return s3d.assembly("part_racing_pedal_box_3pc", *parts)
