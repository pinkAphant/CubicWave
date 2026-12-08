"""shop_mig_welder_cart — 540x960x1080 mm MIG welder on wheeled gas-bottle cart."""
import sand3d as s3d

DARK = ("painted_metal", "#242628")
BLUE = ("painted_metal", "#2e5896")
GREEN = ("painted_metal", "#386e42")
STEEL = ("steel", "#a8abb0")
RUBBER = ("rubber", "#1d1f22")


def build():
    parts = []
    # wheeled cart base 540x960x120
    for sx in (-230, 230):
        for sy in (-400, 400):
            with s3d.facets(8):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_{sx}_{sy}", 90, 40), *RUBBER),
                                    x=sx - 20, y=sy, z=45, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("cart_base", 540, 960, 60), *DARK), z=60))
    # upright cart frame
    for sx in (-240, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"cart_post_{sx}", 40, 40, 900), *DARK), x=sx, y=300, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("cart_top_bar", 520, 40, 40), *DARK), y=300, z=980))
    # angled cart shelf holding the welder
    parts.append(s3d.at(s3d.material(s3d.box("welder_shelf", 500, 500, 40), *DARK), y=40, z=420))
    # blue wire-feed welder body with handle and front nozzle
    parts.append(s3d.at(s3d.material(s3d.box("welder_body", 420, 420, 380), *BLUE), y=40, z=460))
    parts.append(s3d.at(s3d.material(s3d.box("welder_handle", 200, 40, 40), *DARK), y=40, z=840))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("welder_nozzle", 90, 120), *STEEL), y=-170, z=620, rx=90))
    # chained argon cylinder
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("argon_tank", 200, 620), *GREEN), x=170, y=-280, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_valve", 60, 80), *STEEL), x=170, y=-280, z=740))
    # torch gun resting on the shelf
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("torch_grip", 40, 140), *RUBBER), x=-120, y=-120, z=470, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("torch_neck", 20, 120), *STEEL), x=20, y=-120, z=490, ry=90))
    return s3d.assembly("shop_mig_welder_cart", *parts)
