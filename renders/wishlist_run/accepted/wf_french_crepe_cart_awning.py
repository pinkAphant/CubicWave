"""Parisian festival crepe & galette street cart with twin hotplates and striped awning."""
import sand3d as s3d

BODY = ("painted_metal", "#2A588A")
STEEL = ("steel", "#383D42")
RUBBER = ("rubber", "#1E2024")
AWNING_A = ("fabric", "#F4F2EC")
AWNING_B = ("fabric", "#C9382E")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Four rubber wheels at z=0
    with s3d.facets(10):
        for wx in (-520, 520):
            for wy in (-320, 320):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 220, 44), *RUBBER), x=wx, y=wy, z=110, rx=90))

    # Cart body (1350 x 640 x 780 at z=180..960)
    parts.append(s3d.at(s3d.material(s3d.box("cart_body", 1350, 640, 780), *BODY), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1390, 680, 40), *STEEL), z=960))

    # Twin circular hotplates + batter well on counter
    with s3d.facets(12):
        for hx in (-380, -140):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hotplate_{hx}", 220, 36), *STEEL), x=hx, y=-60, z=1000))
        parts.append(s3d.at(s3d.material(s3d.cylinder("batter_well", 160, 60), *BRASS), x=180, y=-60, z=1000))

    # Push handle at +X end
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar", 40, 560, 40), *STEEL), x=695, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_f", 36, 36, 100), *STEEL), x=695, y=-240, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_b", 36, 36, 100), *STEEL), x=695, y=240, z=960))

    # Striped awning on 4 corner posts (z=1000..2100)
    for px in (-620, 620):
        for py in (-270, 270):
            parts.append(s3d.at(s3d.material(s3d.box(f"awning_post_{px}_{py}", 36, 36, 920), *STEEL), x=px, y=py, z=1000))

    for i in range(6):
        sx = -562 + i * 225
        mat = AWNING_A if i % 2 == 0 else AWNING_B
        parts.append(s3d.at(s3d.material(s3d.box(f"awning_stripe_{i}", 225, 740, 30), *mat), x=sx, z=1920))

    return s3d.assembly("wf_french_crepe_cart_awning", *parts)
