"""Classic A-frame wooden picnic table with checkered cloth and condiment caddy."""
import sand3d as s3d

PINE = ("pine", "#8F643E")
RED = ("fabric", "#D82228")
WHITE = ("fabric", "#FFFFFF")
KETCHUP = ("glossy_plastic", "#C92424")
MUSTARD = ("glossy_plastic", "#E0B024")


def build():
    parts = []
    # Angled A-frame pine legs (z=0..420)
    for sx in (-760, 760):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_f_{sx}", 70, 70, 440), *PINE), x=sx, y=-280, z=0, rx=-12))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_b_{sx}", 70, 70, 440), *PINE), x=sx, y=280, z=0, rx=12))
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_bar_{sx}", 60, 620, 56), *PINE), x=sx, z=220))
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_post_f_{sx}", 56, 56, 220), *PINE), x=sx, y=-520, z=200))
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_post_b_{sx}", 56, 56, 220), *PINE), x=sx, y=520, z=200))

    # Attached twin benches (z=380..420)
    parts.append(s3d.at(s3d.material(s3d.box("bench_front", 1800, 280, 40), *PINE), y=-585, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("bench_back", 1800, 280, 40), *PINE), y=585, z=380))

    # Plank tabletop (z=420..460)
    for py in (-240, -80, 80, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"table_plank_{py}", 1800, 150, 40), *PINE), y=py, z=420))

    # Red & white gingham cloth draped over tabletop (z=460..476)
    parts.append(s3d.at(s3d.material(s3d.box("cloth_base", 1820, 740, 16), *RED), z=460))
    for cx in (-720, -360, 0, 360, 720):
        parts.append(s3d.at(s3d.material(s3d.box(f"cloth_stripe_x_{cx}", 160, 740, 10), *WHITE), x=cx, z=470))
    for cy in (-240, 0, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"cloth_stripe_y_{cy}", 1820, 160, 10), *WHITE), y=cy, z=470))

    # Condiment caddy with ketchup & mustard bottles
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("caddy_tray", 260, 140, 24), *PINE), z=480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ketchup_bottle", 64, 160), *KETCHUP), x=-50, z=504))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mustard_bottle", 64, 160), *MUSTARD), x=50, z=504))

    return s3d.assembly("sd_picnic_table_classic_aframe_checked", *parts)
