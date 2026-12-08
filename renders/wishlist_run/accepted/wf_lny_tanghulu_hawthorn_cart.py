"""Street tanghulu candied-fruit pushcart with straw-sheaf pillar and 14 fruit sticks."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
RED = ("fabric", "#D62828")
STRAW = ("pine", "#E0B84C")
STEEL = ("brushed_steel", "#B8C0C8")
GLASS = ("glass", "#D8EEF2")

WIDTH = 1100
DEPTH = 680
HEIGHT = 1850


def build():
    parts = []
    # Two large oak wheels at z=0..680 (ry=90 centers Z at 0, so z=340 puts bottom at 0)
    with s3d.facets(12):
        for side, wx in [("left", -510), ("right", 510)]:
            wheel = s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_{side}", 680, 44), *OAK), x=wx, z=340, ry=90)
            hub = s3d.at(s3d.material(s3d.cylinder(f"wheel_hub_{side}", 120, 64), *STEEL), x=wx - 10, z=340, ry=90)
            parts.extend([wheel, hub])

    # Oak cart body (z=420..860)
    cart_body = s3d.at(s3d.material(s3d.box("cart_body", 980, DEPTH - 80, 440), *OAK), z=420)
    parts.append(cart_body)

    # Twin push handles extending to x=+550 (total width 1100)
    for side, hy in [("front", -220), ("rear", 220)]:
        handle = s3d.at(s3d.material(s3d.box(f"push_handle_{side}", 120, 36, 36), *OAK), x=490, y=hy, z=840)
        parts.append(handle)

    # Glass display canopy on left (-X)
    display_box = s3d.at(s3d.material(s3d.box("display_case", 420, DEPTH - 120, 260), *GLASS), x=-240, z=860)
    parts.append(display_box)

    # Straw-sheaf pillar on right (+X)
    with s3d.facets(8):
        sheaf = s3d.at(s3d.material(s3d.cone("straw_sheaf_pillar", 220, 620, d2=140), *STRAW), x=320, z=860)
        parts.append(sheaf)

    # 14 skewered red fruit sticks (7 on each side of straw pillar)
    with s3d.facets(6):
        for i in range(14):
            sx = 320 + (-90 if i < 7 else 90)
            sy = -180 + (i % 7) * 60
            stick = s3d.at(s3d.material(s3d.cylinder(f"tanghulu_stick_{i}", 12, 320), *OAK), x=sx, y=sy, z=1380)
            fruit = s3d.at(s3d.material(s3d.sphere(f"tanghulu_fruit_{i}", 48), *RED), x=sx, y=sy, z=1700)
            parts.extend([stick, fruit])

    # Red fabric awning reaching z=1850
    awning_post_l = s3d.at(s3d.material(s3d.box("awning_post_l", 40, 40, 990), *OAK), x=-480, y=-280, z=860)
    awning_post_r = s3d.at(s3d.material(s3d.box("awning_post_r", 40, 40, 990), *OAK), x=-480, y=280, z=860)
    awning_roof = s3d.at(s3d.material(s3d.wedge("fabric_awning", 680, DEPTH, 120, top=20), *RED), x=-180, z=1730)
    parts.extend([awning_post_l, awning_post_r, awning_roof])

    return s3d.assembly("wf_lny_tanghulu_hawthorn_cart", *parts)
