"""Street-vending mango sorbet pushcart with spoked wheels, recessed icebox serving well, chalkboard menu, and scalloped parasol."""
import sand3d as s3d

BOX_W, BOX_D, BOX_H = 1040, 620, 560
CART_Z = 240

MANGO = ("painted_metal", "#F5A623")
CREAM = ("painted_metal", "#F5EFE0")
CORAL = ("painted_metal", "#E5593F")
TEAK = ("walnut", "#6E4222")
BRASS = ("brass", "#D8A84E")
RUBBER = ("rubber", "#242629")
STEEL = ("brushed_steel", "#C4CCD2")
LEAF = ("leaf", "#2E7D4F")


def build():
    parts = []
    with s3d.facets(12):
        # Rear main wheels seated at z = 0..460 (center z = 230), centered on y = ±280 via y = wy + h/2
        for tag, wy in (("f", -300), ("b", 300)):
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"cart_wheel_{tag}", 460, 50), *RUBBER),
                x=-380, y=wy + 25, z=230, rx=90,
            )
            hub = s3d.at(
                s3d.material(s3d.cylinder(f"wheel_hub_{tag}", 160, 68), *BRASS),
                x=-380, y=wy + 34, z=230, rx=90,
            )
            parts.extend([wheel, hub])

        # Front support caster leg seated at z = 0..140 and reaching cart_body at z = 240
        caster_wheel = s3d.at(
            s3d.material(s3d.cylinder("front_caster_wheel", 140, 44), *RUBBER),
            x=380, y=22, z=70, rx=90,
        )
        caster_leg = s3d.at(
            s3d.material(s3d.cylinder("front_support_leg", 44, 190), *STEEL),
            x=380, y=0, z=70,
        )
        parts.extend([caster_wheel, caster_leg])

    # Insulated mango-yellow icebox body with recessed top serving well
    cart_body = s3d.box("sorbet_cart_body", BOX_W, BOX_D, BOX_H)
    well_cav = s3d.at(s3d.box("sorbet_well_cavity", 720, 420, 120), x=-60, z=BOX_H - 120)
    cart_body = s3d.cut(cart_body, well_cav)
    s3d.material(cart_body, *MANGO)
    s3d.at(cart_body, z=CART_Z)
    parts.append(cart_body)

    # Cream counter rim cut BEFORE placing on top of cart_body
    counter_rim = s3d.box("cart_counter_trim", BOX_W + 40, BOX_D + 40, 32)
    rim_cav = s3d.at(s3d.box("rim_well_cut", 720, 420, 32), x=-60, z=0)
    counter_rim = s3d.cut(counter_rim, rim_cav)
    s3d.material(counter_rim, *CREAM)
    s3d.at(counter_rim, z=CART_Z + BOX_H)
    parts.append(counter_rim)

    with s3d.facets(12):
        # Sorbet tub canisters protruding cleanly above the well
        for i, tx in enumerate((-260, -60, 140)):
            tub_lid = s3d.at(
                s3d.material(s3d.cylinder(f"sorbet_tub_lid_{i}", 160, 140), *STEEL),
                x=tx, z=CART_Z + BOX_H - 120,
            )
            parts.append(tub_lid)

    # Front chalkboard menu sign embedded 4mm into -Y face
    chalkboard = s3d.at(
        s3d.material(s3d.box("menu_chalkboard", 520, 20, 320), *LEAF),
        y=-BOX_D // 2 - 6, z=CART_Z + 120,
    )
    parts.append(chalkboard)

    # Pushbar handle on +X end
    for tag, py in (("l", -210), ("r", 210)):
        arm = s3d.at(
            s3d.material(s3d.box(f"pushbar_arm_{tag}", 180, 28, 28), *STEEL),
            x=BOX_W // 2 + 90, y=py, z=CART_Z + BOX_H - 40,
        )
        parts.append(arm)
    push_grip = s3d.at(
        s3d.material(s3d.box("pushbar_teak_grip", 32, 460, 32), *TEAK),
        x=BOX_W // 2 + 180, z=CART_Z + BOX_H - 42,
    )
    parts.append(push_grip)

    # Brass parasol pole + coral canopy
    with s3d.facets(12):
        pole = s3d.at(
            s3d.material(s3d.cylinder("parasol_brass_pole", 44, 1360), *BRASS),
            x=380, y=140, z=CART_Z + BOX_H - 120,
        )
        canopy = s3d.at(
            s3d.material(s3d.cone("parasol_canopy", 1360, 260, d2=120), *CORAL),
            x=380, y=140, z=CART_Z + BOX_H + 1040,
        )
        finial = s3d.at(
            s3d.material(s3d.sphere("parasol_finial", 70), *BRASS),
            x=380, y=140, z=CART_Z + BOX_H + 1300,
        )
        parts.extend([pole, canopy, finial])

    return s3d.assembly("mng_mango_sorbet_cart", *parts)
