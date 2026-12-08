"""sd_hayride_wagon_pumpkin_patch_cart — 1100x1650x920 mm slatted pumpkin-patch farm cart.

Four iron-rimmed wooden wheels, flared oak side rails, and a mound of 9 ribbed
plastic pumpkins.
"""
import sand3d as s3d

STEEL = ("steel", "#2A2E34")
OAK = ("oak", "#7A4F2E")
PUMPKIN = ("plastic", "#E86A1E")
STEM = ("bark", "#5A3A1E")

WHEEL_D = 420
BED_Z = 260


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                tag = f"{'l' if sx < 0 else 'r'}_{'f' if sy < 0 else 'b'}"
                wheel = s3d.at(s3d.material(s3d.cylinder(f"wheel_{tag}", WHEEL_D, 90), *STEEL),
                               x=sx * 505, y=sy * 560, z=210, rx=90)
                parts.append(wheel)

    # axle beams tying the wheels together
    for sy in (-1, 1):
        axle = s3d.at(s3d.material(s3d.box(f"axle_{sy}", 1010, 60, 60), *STEEL),
                      y=sy * 560, z=180)
        parts.append(axle)

    # cart bed
    bed = s3d.at(s3d.material(s3d.box("cart_bed", 920, 1500, 40), *OAK), z=BED_Z)
    parts.append(bed)

    # flared side rails: lower slats plus outward-leaning upper slats
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        low = s3d.at(s3d.material(s3d.box(f"rail_low_{tag}", 30, 1500, 60), *OAK),
                     x=sx * 445, z=BED_Z + 40)
        parts.append(low)
        for sy in (-1, 1):
            post = s3d.at(s3d.material(s3d.box(f"rail_post_{tag}_{sy}", 30, 60, 220), *OAK),
                          x=sx * 445, y=sy * 720, z=BED_Z + 40)
            parts.append(post)
        upper = s3d.at(s3d.material(s3d.box(f"rail_upper_{tag}", 30, 1500, 60), *OAK),
                       x=sx * 490, z=BED_Z + 200, ry=sx * 12)
        parts.append(upper)

    # end rails
    for sy in (-1, 1):
        end = s3d.at(s3d.material(s3d.box(f"end_rail_{sy}", 920, 30, 120), *OAK),
                     y=sy * 735, z=BED_Z + 40)
        parts.append(end)

    # mound of 9 ribbed pumpkins
    with s3d.facets(8):
        for i in range(9):
            if i < 4:
                px, py, pz, d = (-220 + i * 150, -300, BED_Z + 40, 220)
            elif i < 8:
                px, py, pz, d = (-160 + (i - 4) * 160, 200, BED_Z + 40, 220)
            else:
                px, py, pz, d = (0, -60, BED_Z + 200, 240)
            pumpkin = s3d.at(s3d.material(s3d.sphere(f"pumpkin_{i}", d), *PUMPKIN),
                             x=px, y=py, z=pz)
            parts.append(pumpkin)
            stem = s3d.at(s3d.material(s3d.box(f"pumpkin_stem_{i}", 30, 30, 60), *STEM),
                          x=px, y=py, z=pz + d - 10)
            parts.append(stem)

    return s3d.assembly("sd_hayride_wagon_pumpkin_patch_cart", *parts)
