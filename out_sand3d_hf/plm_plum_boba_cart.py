"""Street-side plum boba tea cart with spoked wheels, brass canopy poles, glass pearl jar, and cup stack."""
import sand3d as s3d

PLUM_WOOD = ("painted_metal", "#5E234D")
OAK = ("oak", "#C69C6D")
BRASS = ("brass", "#D4A74E")
FABRIC = ("fabric", "#8B3A75")
GLASS = ("glass", "#DCEFF5")
RUBBER = ("rubber", "#222024")
PLUM_PEARL = ("glossy_plastic", "#3A122E")

CART_W = 1100
CART_D = 640
WHEEL_D = 420
COUNTER_Z = 820


def build():
    parts = []
    # Two spoked wheels on left (-X) and front prop legs on right (+X)
    with s3d.facets(12):
        for i, wy in enumerate([-CART_D // 2 - 45, CART_D // 2 + 45]):
            rim = s3d.at(s3d.at(s3d.material(s3d.tube(f"cart_wheel_rim_{i}", WHEEL_D, WHEEL_D - 56, 48), *RUBBER), ry=90), x=-320 - 24, y=wy, z=0)
            hub = s3d.at(s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_hub_{i}", 70, 68), *BRASS), ry=90), x=-320 - 34, y=wy, z=WHEEL_D // 2 - 35)
            axle_stub = s3d.at(s3d.at(s3d.material(s3d.cylinder(f"cart_axle_{i}", 34, 90), *BRASS), rx=90), x=-320, y=-290 if i == 0 else 380, z=WHEEL_D // 2 - 17)
            parts.extend([rim, hub, axle_stub])
            for s in range(4):
                spoke = s3d.at(
                    s3d.at(s3d.material(s3d.box(f"wheel_spoke_{i}_{s}", 16, 16, WHEEL_D - 60), *OAK), rx=s * 45),
                    x=-320 + (s - 1.5) * 4, y=wy, z=28
                )
                parts.append(spoke)

    for i, ly in enumerate([-CART_D // 2 + 60, CART_D // 2 - 60]):
        prop_leg = s3d.at(s3d.material(s3d.box(f"front_prop_leg_{i}", 48, 48, 220), *OAK), x=380, y=ly, z=0)
        parts.append(prop_leg)

    # Cart body cabinet with recessed service well on top
    body_z = 210
    body_h = COUNTER_Z - body_z
    body_raw = s3d.box("cart_body", CART_W, CART_D, body_h)
    well_cut = s3d.at(s3d.box("service_well_cut", 340, 340, 120), x=-180, y=0, z=body_h - 120)
    cart_body = s3d.at(s3d.material(s3d.cut(body_raw, well_cut), *PLUM_WOOD), z=body_z)
    parts.append(cart_body)

    # Oak counter rim around the top
    counter_raw = s3d.box("oak_counter_top", CART_W + 40, CART_D + 40, 34)
    counter_cut = s3d.at(s3d.box("counter_well_cut", 340, 340, 40), x=-180, y=0, z=-2)
    counter_top = s3d.at(s3d.material(s3d.cut(counter_raw, counter_cut), *OAK), z=COUNTER_Z)
    parts.append(counter_top)

    top_z = COUNTER_Z + 34  # 854

    # Boba pearl glass jar & cup dispenser stack on counter
    with s3d.facets(12):
        jar_raw = s3d.cylinder("boba_jar", 190, 240)
        jar = s3d.at(s3d.material(s3d.shell(jar_raw, 12, open="+Z"), *GLASS), x=140, y=-80, z=top_z)
        pearls = s3d.at(s3d.material(s3d.cylinder("tapioca_pearls", 156, 120), *PLUM_PEARL), x=140, y=-80, z=top_z + 10)
        jar_lid = s3d.at(s3d.material(s3d.cylinder("boba_jar_lid", 198, 28), *BRASS), x=140, y=-80, z=top_z + 240)
        cup_stack = s3d.at(s3d.material(s3d.cylinder("cup_stack", 96, 280), *GLASS), x=350, y=100, z=top_z)
        parts.extend([jar, pearls, jar_lid, cup_stack])

        # Four brass canopy poles
        for i, (px, py) in enumerate([
            (-CART_W // 2 + 40, -CART_D // 2 + 40),
            (CART_W // 2 - 40, -CART_D // 2 + 40),
            (-CART_W // 2 + 40, CART_D // 2 - 40),
            (CART_W // 2 - 40, CART_D // 2 - 40),
        ]):
            pole = s3d.at(s3d.material(s3d.cylinder(f"canopy_pole_{i}", 32, 920), *BRASS), x=px, y=py, z=top_z)
            parts.append(pole)

    # Pitched plum fabric canopy awning
    awning_z = top_z + 920
    awning = s3d.at(s3d.material(s3d.wedge("plum_awning", CART_W + 120, CART_D + 140, 180, top=160), *FABRIC), z=awning_z)
    parts.append(awning)

    # Push handle on -X side
    push_bar = s3d.at(s3d.material(s3d.box("push_handle_bar", 80, CART_D - 160, 28), *BRASS), x=-CART_W // 2 - 30, y=0, z=COUNTER_Z - 30)
    parts.append(push_bar)

    return s3d.assembly("plm_plum_boba_cart", *parts)
