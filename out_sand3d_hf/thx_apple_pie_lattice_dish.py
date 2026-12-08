import sand3d as s3d

CERAMIC = ("ceramic", "#2563eb")
PASTRY = ("oak", "#d9a05b")
APPLE = ("oak", "#b45309")
CREAM = ("snow", "#fff4df")


def build():
    parts = []
    with s3d.facets(8):
        plate = s3d.shell(s3d.cone("fluted_blue_pie_plate", 218, 38, d2=255), 10, open="+Z")
        parts.append(s3d.at(s3d.material(plate, *CERAMIC), z=0))
        filling = s3d.cylinder("cinnamon_apple_filling", 218, 12)
        parts.append(s3d.at(s3d.material(filling, *APPLE), z=28))
        parts.append(s3d.at(s3d.material(s3d.dome("vanilla_ice_cream", 66, 34), *CREAM), x=64, y=42, z=32))
        for i in range(4):
            a = i * 45
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"apple_bubble_{i}", 24, 12), *APPLE), x=-62 + i * 35, y=-55 + (i % 2) * 25, z=43, rz=a))
    for i, x in enumerate((-66, -22, 22, 66)):
        parts.append(s3d.at(s3d.material(s3d.box(f"pastry_lattice_x_{i}", 16, 190 - abs(x), 10), *PASTRY), x=x, z=46))
    for i, y in enumerate((-66, -22, 22, 66)):
        parts.append(s3d.at(s3d.material(s3d.box(f"pastry_lattice_y_{i}", 190 - abs(y), 16, 10), *PASTRY), y=y, z=40))
    return s3d.assembly("thx_apple_pie_lattice_dish", *parts)
